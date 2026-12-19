"""Keep every application and lead file in the one template (WORKFLOW.md).

Fixed frontmatter key order, every template key present (empty if unknown),
fixed section order. Content is only moved, never dropped: a file whose body
lines would not all survive is skipped and reported instead of rewritten.
Run by build_dashboard.py on every rebuild, or alone: python3 scripts/normalize_files.py
"""
import sys, re
from pathlib import Path

APP_KEYS = ["company","role","status","applied","found","source","location","work_model","scope",
    "jd_link","cv_version","contact","follow_up","next_step","gmail",
    "fit_role","fit_stack","fit_gates","fit_path","fit_note","blurb"]
APP_OPTIONAL = ["verdict","pitch","salary_est","track"]
APP_SECTIONS = ["Stack Required","Tech Gap","Red Flags","Keywords Optimized","Notes"]
LEAD_KEYS = ["company","target_role","contact","relationship","connection_type","warmth","status",
    "follow_up","next_step","linked_application"]
LEAD_SECTIONS = ["Notes"]

def split(text, path):
    m = re.match(r'---\n(.*?)\n---\n?(.*)\Z', text, re.S)
    if not m: raise ValueError(f"no frontmatter: {path}")
    pairs = []
    for line in m.group(1).split('\n'):
        if not line.strip(): continue
        k, sep, v = line.partition(':')
        if not sep or not re.fullmatch(r'\w+', k.strip()): raise ValueError(f"odd frontmatter line in {path}: {line!r}")
        pairs.append((k.strip(), v.strip()))
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)): raise ValueError(f"duplicate key in {path}")
    return dict(pairs), keys, m.group(2)

def sections(body, path):
    parts = re.split(r'^## (.+)$', body, flags=re.M)
    pre = parts[0].strip()
    secs = {}
    order = []
    for i in range(1, len(parts), 2):
        name = parts[i].strip(); content = parts[i+1].strip('\n')
        if name in secs: secs[name] += '\n' + content
        else: secs[name] = content; order.append(name)
    return pre, secs, order

def norm(path, keys_req, keys_opt, canon):
    text = Path(path).read_text(encoding='utf-8')
    fm, order, body = split(text, path)
    out_keys = list(keys_req) + [k for k in keys_opt if k in fm] + [k for k in order if k not in keys_req and k not in keys_opt]
    head = '\n'.join(f"{k}: {fm.get(k, '')}".rstrip() for k in out_keys)
    pre, secs, sorder = sections(body, path)
    extra = [s for s in sorder if s not in canon]
    names = [s for s in canon if s != 'Notes'] + extra + ['Notes']
    chunks = []
    if pre: chunks.append(pre)
    for s in names:
        c = secs.get(s, '').strip()
        if not c or re.fullmatch(r'<!--.*?-->', c, re.S): c = 'Not recorded.'
        chunks.append(f"## {s}\n{c}")
    new = f"---\n{head}\n---\n\n" + '\n\n'.join(chunks) + '\n'
    # guard: every non-blank line of the old body must survive
    old_lines = {l.strip() for l in body.split('\n') if l.strip() and not l.startswith('## ') and not re.fullmatch(r'<!--.*?-->', l.strip())}
    missing = [l for l in old_lines if l not in new]
    # don't touch / this guard is what makes it safe to run unattended in the daily sweep
    if missing: raise ValueError(f"{path}: would lose lines, left as is")
    if new != text: Path(path).write_text(new, encoding='utf-8'); return True
    return False

ROOT = Path(__file__).resolve().parent.parent


def normalize_all(root=ROOT):
    """Return (changed count, warnings)."""
    changed, warnings = 0, []
    jobs = [(p, APP_KEYS, APP_OPTIONAL, APP_SECTIONS) for p in sorted(root.glob('applications/*.md'))]
    jobs += [(p, LEAD_KEYS, [], LEAD_SECTIONS) for p in sorted(root.glob('leads/*.md')) if p.name != 'network-map.md']
    for job in jobs:
        try:
            changed += norm(*job)
        except ValueError as e:
            warnings.append(str(e))
    return changed, warnings


if __name__ == "__main__":
    n, w = normalize_all()
    print(f"normalized {n} files")
    for x in w: print("WARNING:", x)
