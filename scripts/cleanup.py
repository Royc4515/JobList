"""Retention rules for JobList (WORKFLOW.md, "Cleanup and retention").

Dry run by default: prints what each rule would move and what is kept, and why.
  python3 scripts/cleanup.py            # report only
  python3 scripts/cleanup.py --apply    # git mv the candidates into closed/ and log each one

Nothing is ever deleted here. Files move to closed/applications/ or closed/leads/,
where they stay searchable; hard deletion is Roy's call only.
"""
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPS = ROOT / "applications"
LEADS = ROOT / "leads"
CLOSED = ROOT / "closed"  # don't touch / not "archive/": .gitignore hides that name for local data snapshots
QUESTIONS = ROOT / "QUESTIONS.md"

# Days since the file's last dated activity before each rule fires.
NOT_SUBMITTED_DAYS = 30   # Roy's standing 30-day rule for roles never applied to
GATED_OR_CLOSED_DAYS = 14  # a failed hard gate or a verified closed posting needs no 30-day wait
DROPPED_DAYS = 30
REJECTED_DAYS = 90         # rejections stay visible a quarter, for re-applying to the same company
DEAD_LEAD_DAYS = 60

ACTIVE = {"submitted", "in-review", "interview", "offer"}
DATE = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")
# don't touch / Roy's standing rule (15.12): never auto-remove anything tied to a person
CONTACT_WORDS = re.compile(r"\breferr|הפני|ממליץ", re.I)


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    data = {}
    for line in (m.group(1).splitlines() if m else []):
        k, sep, v = line.partition(":")
        if sep:
            data[k.strip()] = v.split(" #", 1)[0].strip()
    return data


def last_activity(text, fm):
    """Newest date written in the file: found, applied, or any dated Notes line.

    Dates in the file, not git history: a format-only commit (like the 19.12
    normalization) touches every file and would make everything look fresh.
    """
    notes = text.split("## Notes", 1)[1] if "## Notes" in text else ""
    dates = DATE.findall(notes) + [fm.get(k, "") for k in ("found", "applied")]
    dates = [d for d in dates if DATE.fullmatch(d)]
    return max(dates) if dates else None


def open_question_files():
    if not QUESTIONS.exists():
        return set()
    names = set()
    for line in QUESTIONS.read_text(encoding="utf-8").splitlines():
        if line.startswith("- [ ]"):
            names.update(Path(p).name for p in re.findall(r"(?:applications|leads)/[\w.-]+\.md", line))
    return names


def has_contact(text, fm):
    notes = text.split("## Notes", 1)[1] if "## Notes" in text else ""
    return bool(fm.get("contact")) or bool(CONTACT_WORDS.search(notes))


def lead_links():
    """Application file names that some lead points at via linked_application:."""
    return {frontmatter(p.read_text(encoding="utf-8")).get("linked_application", "").split("/")[-1]
            for p in LEADS.glob("*.md")} - {""}


def judge_app(path, today, asked, linked=frozenset()):
    """Return ("move" | "keep", reason) when a rule fires, else (None, None).

    Rules first, exemptions second, so the report lists exactly the files a
    rule wanted to move and says what saved each one.
    """
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    status = fm.get("status", "")
    last = last_activity(text, fm)
    if status in ACTIVE or not last:
        return None, None
    age = (today - date.fromisoformat(last)).days
    why = None
    if status == "not-submitted":
        gated = fm.get("fit_gates", "").strip() == "0"
        closed = re.search(r"^\d{4}-\d\d-\d\d - Posting (closed|no longer live)", text, re.M)
        if (gated or closed) and age > GATED_OR_CLOSED_DAYS:
            why = f"not submitted, {'gated out' if gated else 'posting closed'}, {age} days quiet"
        elif not fm.get("applied") and age > NOT_SUBMITTED_DAYS:
            why = f"never applied, {age} days quiet"
    elif status == "dropped" and age > DROPPED_DAYS:
        why = f"dropped, {age} days quiet"
    elif status == "rejected" and age > REJECTED_DAYS:
        why = f"rejected, {age} days quiet"
    if not why:
        return None, None
    if path.name in asked:
        return "keep", why + "; kept: open question in QUESTIONS.md"
    if has_contact(text, fm) or path.name in linked:
        return "keep", why + "; kept: has a contact or referral"
    return "move", why


def judge_lead(path, today, asked, active_links):
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if fm.get("status") != "dead" or path.name in asked:
        return None, None
    if fm.get("linked_application", "").split("/")[-1] in active_links:
        return "keep", "linked to an active application"
    notes = text.split("## Notes", 1)[1] if "## Notes" in text else ""
    dates = DATE.findall(notes)
    if dates and (today - date.fromisoformat(max(dates))).days > DEAD_LEAD_DAYS:
        return "move", f"dead lead, {(today - date.fromisoformat(max(dates))).days} days quiet"
    return None, None


def plan(today):
    asked = open_question_files()
    active_links = {p.name for p in APPS.glob("*.md")
                    if frontmatter(p.read_text(encoding="utf-8")).get("status") in ACTIVE}
    linked = lead_links()
    moves, kept = [], []
    for p in sorted(APPS.glob("*.md")):
        verdict, why = judge_app(p, today, asked, linked)
        (moves if verdict == "move" else kept if verdict == "keep" else []).append((p, why))
    for p in sorted(LEADS.glob("*.md")):
        if p.name == "network-map.md":
            continue
        verdict, why = judge_lead(p, today, asked, active_links)
        (moves if verdict == "move" else kept if verdict == "keep" else []).append((p, why))
    return moves, kept


def apply(moves, today, agent):
    for p, why in moves:
        dest = CLOSED / p.parent.name / p.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with p.open("a", encoding="utf-8") as f:
            f.write(f"{today} - Moved to closed/ by cleanup ({agent}): {why}.\n")
        subprocess.run(["git", "-C", str(ROOT), "mv", str(p), str(dest)], check=True)


if __name__ == "__main__":
    today = date.today()
    moves, kept = plan(today)
    print(f"Would move {len(moves)} file(s) to closed/:")
    for p, why in moves:
        print(f"  {p.relative_to(ROOT)} - {why}")
    print(f"Kept although a rule fired ({len(kept)}):")
    for p, why in kept:
        print(f"  {p.relative_to(ROOT)} - {why}")
    if "--apply" in sys.argv:
        agent = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--agent=")), "unknown-agent")
        apply(moves, today, agent)
        print(f"Moved {len(moves)} file(s). Add one ACTIVITY.md entry listing them.")
