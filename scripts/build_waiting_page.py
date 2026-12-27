#!/usr/bin/env python3
"""Build a shareable "waiting for an answer" page from applications/*.md.

Picks every role whose status means Roy applied and has no final answer yet
(submitted, in-review, interview, offer) and writes a self-contained HTML page,
grouped by company, to out/waiting.html. Only public-safe fields are exported:
no contacts, Gmail notes or fit scores, since the page is meant to be shared.
The optional `blurb:` frontmatter key (a 1-2 sentence role description) is shown
under the role title.

Roles whose posting is closed / no longer live (a dated "Posting closed" note in
the tracker file) are left off the page entirely, and a company with no remaining
roles disappears. Their tracker status is unchanged: they are not rejections.

A second list, "to apply", holds roles Roy has NOT submitted yet: status
not-submitted, an ISO `found:` date within RECENT_DAYS of the build date, fit_gates
above 0 (no failed hard gate) and a live posting. Roles without `found:` never
appear. It exports only company, role, location, blurb, link and found date: no
fit scores, contacts or referral info.

Every role also carries `cv`: the id of its tailored CV in the page's db
(`cvs/<cv>` = {asset, file}). It is the `Roy_Carmelli_CV...` name from the
`cv_version:` frontmatter (so roles that sent the same file share it), or
"role-<file stem>" when `cv_version` names no file. Only that name is exported;
the PDF itself lives in the Artifact's asset store, never in this public repo.

Days-waiting is computed in the browser, so the page stays accurate between
rebuilds. Roles past STALE_DAYS move to a separate "no answer" section.
Stdlib only.

Usage:  python scripts/build_waiting_page.py
"""
import hashlib
import json
import re
from datetime import date, timedelta
from pathlib import Path

from build_dashboard import ROOT, load_apps, load_leads

TEMPLATE = ROOT / "scripts" / "waiting_template.html"
OUT = ROOT / "out" / "waiting.html"

WAITING_STATUSES = ("offer", "interview", "in-review", "submitted")
# After this many days with no answer a role moves to the page's "no answer"
# section. Almost every answer in this tracker arrived within ~7 weeks.
STALE_DAYS = 50
# A not-submitted role counts as "to apply" while it was found within this many days.
RECENT_DAYS = 7
REFERRAL_LEAD_STATUSES = ("referred", "responded")
CLOSED_PATTERN = re.compile(r"posting (closed|no longer live)", re.IGNORECASE)
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
COMPANY_SUFFIXES = (" Ltd.", " Ltd", " Inc.", " Inc")
CV_NAME = re.compile(r"Roy_Carmelli_CV[A-Za-z0-9_]*")


def clean_company(name):
    for suffix in COMPANY_SUFFIXES:
        if name.endswith(suffix):
            return name[: -len(suffix)].strip()
    return name.strip()


def company_key(name):
    """Stable ASCII id for a company, used as its document id in the page's db.

    Non-Latin names (e.g. Hebrew) fall back to a short hash so the key stays
    inside the db path grammar.
    """
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug or "c-" + hashlib.sha1(name.encode("utf-8")).hexdigest()[:10]


def public_link(value):
    """Only real URLs are shared; placeholders like 'לינק למשרה' are dropped."""
    value = (value or "").strip()
    return value if value.startswith(("http://", "https://")) else ""


def iso_or_empty(value):
    value = (value or "").split("#", 1)[0].strip()
    return value if ISO_DATE.match(value) else ""


def cv_key(app):
    """The db id of the role's tailored CV (see the module docstring)."""
    value = app.get("cv_version", "").split("#", 1)[0].strip()
    match = CV_NAME.search(value)
    if match:
        return match.group(0)
    if value == "General":
        return "Roy_Carmelli_CV_General"
    stem = Path(app.get("_file", "")).stem
    return "role-" + (re.sub(r"[^A-Za-z0-9_-]+", "-", stem).strip("-") or "unknown")


def role_id(app):
    """Stable db-safe id of a role (its file stem), the key of `progress/<id>`."""
    stem = Path(app.get("_file", "")).stem
    return re.sub(r"[^A-Za-z0-9_-]+", "-", stem).strip("-") or "unknown"


def referred_files(leads):
    return {
        lead.get("linked_application", "").strip()
        for lead in leads
        if lead.get("status") in REFERRAL_LEAD_STATUSES
    }


PREP_DIR = re.compile(r"prep/([A-Za-z0-9_-]+)")
REPO_TREE = "https://github.com/Royc4515/JobList/tree/main/prep/"


def prep_link(body):
    """Link to the role's prep kit (prep/<dir>/ in this public repo), if its notes name one."""
    for name in PREP_DIR.findall(body):
        if (ROOT / "prep" / name).is_dir():
            return REPO_TREE + name
    return ""


def shared(app):
    """`share: no` keeps a role off the page, e.g. a lead known only by a person's name."""
    return str(app.get("share", "") or "").split("#", 1)[0].strip().lower() not in ("no", "false")


def public_name(app):
    """`public_company:` wins, because `company:` may name a contact and guests see this page."""
    return clean_company(app.get("public_company", "") or app.get("company", ""))


def to_entry(app, body, referred):
    contact = app.get("contact", "")
    company = public_name(app)
    return {
        "id": role_id(app),
        "company": company,
        "company_key": company_key(company),
        "role": app.get("role", "").strip(),
        "status": app["status"],
        "applied": iso_or_empty(app.get("applied")),
        "location": app.get("location", "").strip(),
        "work_model": app.get("work_model", "").split("#", 1)[0].strip(),
        "blurb": app.get("blurb", "").strip(),
        "link": public_link(app.get("jd_link")),
        "referral": app["_file"] in referred or "referral" in contact.lower(),
        "posting_closed": bool(CLOSED_PATTERN.search(body)),
        "cv": cv_key(app),
        "follow_up": iso_or_empty(app.get("follow_up")),
        "prep": prep_link(body),
    }


def collect(apps, leads, read_body):
    referred = referred_files(leads)
    entries = (
        to_entry(app, read_body(app["_file"]), referred)
        for app in apps
        if app.get("status") in WAITING_STATUSES and shared(app)
    )
    return [e for e in entries if not e["posting_closed"]]


# Roy's own call on a not-submitted role (`verdict:` frontmatter), best first.
VERDICTS = {"strong": 0, "apply": 1, "long-shot": 2, "side": 3}


def to_todo_entry(app):
    verdict = str(app.get("verdict", "") or "").strip()
    return {
        "id": role_id(app),
        "company": public_name(app),
        "role": app.get("role", "").strip(),
        "location": app.get("location", "").strip(),
        "blurb": app.get("blurb", "").strip(),
        "link": public_link(app.get("jd_link")),
        "found": iso_or_empty(app.get("found")),
        "cv": cv_key(app),
        "pitch": str(app.get("pitch", "") or "").strip(),
        "salary": str(app.get("salary_est", "") or "").strip(),
        "verdict": verdict if verdict in VERDICTS else "",
    }


def passes_gates(app):
    try:
        return int(str(app.get("fit_gates", "")).split("#", 1)[0].strip()) > 0
    except ValueError:
        return False  # unknown gate status: do not surface it


def collect_todo(apps, read_body, today):
    """Not-submitted, gate-passing, live roles found in the last RECENT_DAYS days."""
    oldest = today - timedelta(days=RECENT_DAYS)
    out = []
    for app in apps:
        if app.get("status") != "not-submitted" or not shared(app):
            continue
        found = iso_or_empty(app.get("found"))
        if not found or not (oldest <= date.fromisoformat(found) <= today):
            continue
        if not passes_gates(app) or CLOSED_PATTERN.search(read_body(app["_file"])):
            continue
        out.append(to_todo_entry(app))
    # Best verdict first, then newest find.
    out.sort(key=lambda e: (e["found"], e["company"], e["role"]), reverse=True)
    return sorted(out, key=lambda e: VERDICTS.get(e["verdict"], len(VERDICTS)))


def _json_block(value):
    # Keep a stray "</script>" in any field from closing the data block early.
    return json.dumps(value, ensure_ascii=False, indent=1).replace("</", "<\\/")


def render(entries, built_on, todo=()):
    html = TEMPLATE.read_text(encoding="utf-8")
    return (
        html.replace("__TODO__", _json_block(list(todo)))
        .replace("__DATA__", _json_block(entries))
        .replace("__RECENT_DAYS__", str(RECENT_DAYS))
        .replace("__BUILT__", built_on)
        .replace("__STALE_DAYS__", str(STALE_DAYS))
    )


def main():
    apps = load_apps()

    def read_body(rel):
        return (ROOT / rel).read_text(encoding="utf-8")

    entries = collect(apps, load_leads(), read_body)
    todo = collect_todo(apps, read_body, date.today())
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(render(entries, date.today().isoformat(), todo), encoding="utf-8")
    companies = len({e["company"] for e in entries})
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(entries)} roles at {companies} companies; "
          f"{len(todo)} to apply")


if __name__ == "__main__":
    main()
