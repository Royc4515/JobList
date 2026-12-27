#!/usr/bin/env python3
"""Build Roy's private CV download page from this repo: out/cv-page/index.html.

The page (artifact 2UjBUsS3ejJUwmSYwgfaDM) used to be edited by hand and drifted from
cvs/. Now the repo decides: every PDF in cvs/ gets one button, labelled from the
application that names it in `cv_version:`. Publish index.html together with the PDFs
that changed, and remove from the page any PDF that is no longer in cvs/.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_cv_index import APPS, cv_key, frontmatter  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
STATUS = {"not-submitted": "עוד לא הוגש", "submitted": "הוגש", "in-review": "בבדיקה",
          "interview": "ראיון", "offer": "הצעה", "rejected": "נדחה", "dropped": "ירד"}
BASE = [("Roy_Carmelli_CV.pdf", "אנגלית, העדכני (22.12)"),
        ("Roy_Carmelli_CV_HE.pdf", "עברית (18.12)")]
OLD = [("Roy_Carmelli_CV_General.pdf", "הבסיס מיוני"),
       ("Roy_Carmelli_CV_old_25-11.pdf", "הבסיס מ-25.11")]

CSS = """
:root{--bg:#f6f7f9;--card:#fff;--ink:#1b2230;--muted:#5a6375;--line:#d8dce4;--accent:#2f4fa0}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#13161c;--card:#1b1f28;--ink:#eef0f4;--muted:#aab2c2;--line:#333a48;--accent:#a9bdf5}}
:root[data-theme="dark"]{--bg:#13161c;--card:#1b1f28;--ink:#eef0f4;--muted:#aab2c2;--line:#333a48;--accent:#a9bdf5}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Arial,sans-serif}
main{max-width:560px;margin:0 auto;padding:32px 16px}
h1{font-size:1.5rem;margin:0 0 4px}
h2{font-size:1.05rem;margin:28px 0 10px}
p{color:var(--muted);margin:0 0 20px}
ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
button{width:100%;font:inherit;cursor:pointer;text-align:start;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 16px;background:var(--card);border:1px solid var(--line);border-radius:10px;color:var(--ink)}
button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
b{display:block;font-weight:600}
small{color:var(--muted);font-size:.88rem}
button>span:last-child{color:var(--accent);white-space:nowrap;font-size:.95rem}
"""

# The page runs in a frame that may block plain downloads, so the runtime's own
# downloads helper is used first and a new tab is only the fallback.
JS = """
(async function () {
  var msg = document.getElementById("msg");
  var dlp = window.claude && window.claude.use ? window.claude.use("downloads") : Promise.resolve(null);
  document.querySelectorAll("button[data-file]").forEach(function (b) {
    b.addEventListener("click", async function () {
      var name = b.dataset.file;
      var downloads = await dlp;
      if (!downloads) { window.open(name, "_blank"); return; }
      try {
        var blob = await (await fetch(name)).blob();
        await downloads.save({ filename: name, data: blob });
        msg.textContent = "נשמר: " + name;
      } catch (e) {
        if (e && e.code === "declined") return;
        msg.textContent = "ההורדה לא עבדה כאן. אפשר לפתוח את הקובץ בלשונית חדשה.";
        window.open(name, "_blank");
      }
    });
  });
})();
"""


def button(name, title, sub):
    e = html.escape
    return (f'<li><button data-file="{e(name)}"><span><b dir="auto">{e(title)}</b>'
            f'<small dir="auto">{e(sub)}</small></span><span>הורדה</span></button></li>')


def main():
    pdfs = {p.name for p in (ROOT / "cvs").glob("*.pdf")}
    roles = {}
    for path in APPS.glob("*.md"):
        fm = frontmatter(path.read_text(encoding="utf-8"))
        roles.setdefault(cv_key(fm.get("cv_version", "")), []).append(fm)
    special = {n for n, _ in BASE + OLD}
    rows = []
    for name in pdfs - special:
        used = sorted(roles.get(name, []), key=lambda f: f.get("applied") or f.get("found") or "", reverse=True)
        if used:
            f = used[0]
            date = f.get("applied") or f.get("found") or ""
            dm = f"{int(date[8:10])}.{int(date[5:7])}" if len(date) == 10 else ""
            state = STATUS.get(f.get("status", ""), f.get("status", ""))
            sub = " · ".join(x for x in (f.get("role", ""), " ".join(x for x in (state, dm) if x)) if x)
            if len(used) > 1:
                sub += f" · ועוד {len(used) - 1}"
            rows.append((date, name, f.get("company", ""), sub))
        else:
            rows.append(("", name, name[len("Roy_Carmelli_CV_"):-4].replace("_", " "), "לא רשומה משרה לקובץ הזה"))
    rows.sort(key=lambda r: (r[0], r[1]), reverse=True)
    part = lambda items: "\n".join(button(n, t, n) for n, t in items if n in pdfs)
    out = ROOT / "out" / "cv-page"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(
        '<!doctype html>\n<html lang="he" dir="rtl"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>קורות חיים להורדה</title><style>{CSS}</style></head><body><main>\n"
        f'<h1>קורות חיים</h1>\n<p id="msg">{len(pdfs)} קבצים, אותם קבצים כמו בריפו JobList. לחיצה מורידה PDF.</p>\n'
        f"<h2>בסיס</h2>\n<ul>\n{part(BASE)}\n</ul>\n<h2>לפי משרה, מהחדש לישן</h2>\n<ul>\n"
        + "\n".join(button(n, c, s) for _, n, c, s in rows)
        + f"\n</ul>\n<h2>גרסאות בסיס ישנות</h2>\n<ul>\n{part(OLD)}\n</ul>\n</main>\n<script>{JS}</script></body></html>\n",
        encoding="utf-8")
    print(f"Wrote out/cv-page/index.html: {len(pdfs)} PDFs")


if __name__ == "__main__":
    main()
