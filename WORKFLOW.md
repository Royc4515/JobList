# WORKFLOW - how this tracker is kept

This repo is the single source of truth for Roy's job search. Anything known about a
role, a contact or a CV lives here first, so Roy can read and edit it by hand from
anywhere, and every Claude session (chat, thread, routine, local agent) works the same
way. A fact that is only in a chat, a page or someone's memory does not count until it
is written here.

## Layout

| Path | What | Edited by |
| --- | --- | --- |
| `applications/<company>-<role>.md` | One file per role: status, dates, CV sent, contacts, next step, change log | hand or agent |
| `leads/<person-or-company>.md` | One file per networking contact | hand or agent |
| `leads/network-map.md` | Who to ask about which company | hand or agent |
| `cvs/*.pdf` | Every CV PDF, named exactly as `cv_version:` says | agent or hand |
| `cvs/README.md` | Which CV file went to which role (generated) | never by hand |
| `cv_emphasis/<Variant>.json` | Emphasis choices for each tailored CV | agent |
| `prep/<company>-<role>/` | Interview and assignment prep kits | hand or agent |
| `closed/applications/`, `closed/leads/` | Retired files moved by `scripts/cleanup.py` | the script |
| `templates/` | The one template for applications and leads | rarely |
| `README.md` | Dashboard between the DASHBOARD markers (generated) | never inside the markers |
| `PROFILE.md`, `CV_EMPHASIS.md` | Targets, hard gates, fit rubric, CV method | Roy |

Every CV PDF that was built or sent lives in `cvs/` under the exact name in the application's
`cv_version:` (Roy's decision, 2026-12-19: the repo is public, and his own phone and email in the
CVs are fine). Never commit an ID number, a transcript or grade sheet, or anyone else's phone
number: check a PDF's text (`pdftotext file.pdf -`) before adding it. The source that builds the
CVs is here too (`scripts/build_base_cv.py`, `scripts/tailor_cv.py`, `scripts/style_cv.py`, `cv_emphasis/`).

## One template per file

Every application file has the same frontmatter keys in the same order, then the same
sections, in this order: Stack Required, Tech Gap, Red Flags, Keywords Optimized, Notes.
Unknown values stay empty; an empty section says "Not recorded.". Copy
`templates/application.md` (or `templates/lead.md`) for a new file.
`scripts/normalize_files.py` puts any file back into the template and runs on every
dashboard rebuild, so a hand edit in the wrong order is fixed, never lost (a file it
cannot fix without dropping text is left alone and reported as a WARNING).

Fields that must always be filled when known:
- `company`, `role`, `status`, `jd_link`, `found`, `source`
- `applied` (date of the confirmation mail, or Roy's word) once submitted
- `cv_version`: the exact PDF file name sent, e.g. `Roy_Carmelli_CV_Gentex.pdf`
- `contact`: who is involved there (referrer, recruiter, interviewer)
- `next_step` + `follow_up`: the next action and its date, while the process is open
- `gmail`: one line, the latest status as the mail shows it (Hebrew is fine)

## Status values

| status | Meaning |
| --- | --- |
| `not-submitted` | Found, worth applying, not sent yet (a lead with no role is a file in `leads/`) |
| `submitted` | Sent; proof is a confirmation mail or Roy's own word |
| `in-review` | The company says it is reviewing / still in the pipeline |
| `interview` | Any interview, call, test or home assignment is scheduled or under way |
| `offer` | An offer arrived |
| `rejected` | The company said no, or closed the posting after Roy applied |
| `dropped` | Roy chose not to apply or to stop (say why in Notes) |

A not-submitted posting that closed gets a Notes line `YYYY-MM-DD - Posting closed ...`;
the dashboard moves it out of the queue. These values are read by the dashboard, the
shared waiting page and their tests, so do not invent new ones.

## Change log (Notes)

Every change gets one dated line at the end of `## Notes`, newest last:
`YYYY-MM-DD - what happened (source: mail from X / Roy in chat / careers page)`.
Old lines are never deleted or rewritten; a correction is a new line.

## CVs

- Base CV: `Roy_Carmelli_CV.pdf` (English) and `Roy_Carmelli_CV_HE.pdf` (Hebrew). When the base
  changes, add a dated line to the "Base CV" list in `scripts/build_cv_index.py`.
- Tailored: `Roy_Carmelli_CV_<Variant>.pdf`, one variant per role or role family, built from the
  current base with `tailor_cv.py` then `style_cv.py`; decisions go in `cv_emphasis/<Variant>.json`.
- Add every new CV PDF to `cvs/` in the same commit that sets `cv_version:`, and update the
  CV page in the same step: `python3 scripts/build_cv_page.py`, then publish `out/cv-page/index.html`
  and the changed PDFs. The PDFs on the page and in `cvs/` must be the same files (compare sha256).
- Never rename a PDF that was already sent: `cv_version:` and the CV page point at it by name.
  The date it was built is on the CV page and in the role's Notes line.

## Before reporting anything

Check the repo and Gmail first, then report. Status comes from the newest mail
(confirmation, rejection, invite), not from memory or an earlier summary. A job-board
digest is not an application. If Gmail and the repo disagree, the mail wins and the file
gets a dated Notes line saying so.

## Making a change

1. Edit or add the files under `applications/` or `leads/` (copy from `templates/`).
2. `python3 scripts/build_dashboard.py` - normalizes every file, rebuilds the README
   dashboard and `cvs/README.md`.
3. If you touched a script: `python3 scripts/test_build_dashboard.py` and
   `python3 scripts/test_build_waiting_page.py`.
4. Commit and push to `main`. Commit message format:
   `[status|lead|cv|prep|dashboard|tooling] <company> - <what changed>`,
   one line per company for a batch, e.g.
   `[status] Cover - rejected 17.12 (posting closed)`.
5. Claude agents also republish the shared waiting page after status changes (CLAUDE.md, "Shareable page").

## Agents working together

Several agents write here: Claude (the daily Gmail sweep routine, the job-ranking routine,
chat and task threads, Claude Code on Roy's computer), Antigravity, Muse, and Roy by hand.
Every agent's entry point is [`AGENTS.md`](AGENTS.md). They never talk directly; they
talk through the repo. Two files carry it:

- **[`ACTIVITY.md`](ACTIVITY.md)** - the shared log. This is how agents listen to each other.
- **[`QUESTIONS.md`](QUESTIONS.md)** - open questions for Roy, the only place to put them.

The README dashboard shows the open questions and the latest log entries at the top.

### Before you write (listen)
1. `git pull` (or fetch and rebase). Never work from a stale clone.
2. Read the newest entries in `ACTIVITY.md` and its Claims list.
3. Read the `## Notes` log of every file you are about to change.
4. Check `QUESTIONS.md`: if a file you are touching has an open question, do not decide
   it yourself; build around it.
5. If another agent claimed the file less than 6 hours ago, leave it and log that you skipped it.

### While you work (claim)
For work that spans more than one commit or more than a few minutes, add a line under
`## Claims` in ACTIVITY.md and push it first:
`- 2026-12-19 18:00 | <agent> | <files or company> | <what you are doing>`.
Delete the line in your final commit. A claim older than 6 hours is stale: take it over
and say so in your log entry.

### After you write (explain)
Add one entry to the end of `## Log` in ACTIVITY.md, in this fixed form:

`- YYYY-MM-DD HH:MM (Israel time) | <agent> | <what changed, with the source> | Open: <unverified, assumed or unfinished> | Next: <what the next agent or Roy should do or check>`

Name the agent the same way every time: `claude-sweep` (Daily JobList Gmail Sweep),
`claude-ranking` (job-ranking routine), `claude-thread` (a Claude chat or task thread),
`claude-local` (Claude Code on Roy's computer), `antigravity`, `muse`, `roy`.
What the next agent must be able to learn from your entry and the file's Notes line:
- why a status changed and the proof (which mail, from whom, which date);
- what you assumed or could not verify, said as such;
- what is still open and who it waits on.
A question only Roy can answer goes to QUESTIONS.md, not into the log.

### Conflicts and Roy's edits
- Roy's hand edits win. Never revert or overwrite a change Roy made; if it contradicts
  Gmail, add a Notes line and a QUESTIONS.md line instead.
- Never overwrite a newer Notes line or a newer status written by another agent; add
  your finding as a new dated line and log the disagreement.
- Small commits, pushed right away, in the commit format above. On a rejected push:
  rebase on the new `main`, re-read what changed, re-run `build_dashboard.py`, push again.
  Never force-push `main`.
- `README.md` dashboard and `cvs/README.md` conflicts: don't merge them by hand, take
  either side and rebuild.

## Cleanup and retention

Nothing is hard-deleted by an agent. Old files move to `closed/applications/` or
`closed/leads/` (searchable, out of the dashboard). Only Roy deletes for good, or an agent
on Roy's explicit word in that conversation, logged in ACTIVITY.md.

`python3 scripts/cleanup.py` prints what the rules below would move and what was saved by an
exemption; `--apply --agent=<name>` does the moves with `git mv`, adds a dated Notes line to
each file, and you then add one ACTIVITY.md entry listing them. Age is counted from the newest
date written in the file (`found:`, `applied:`, any dated Notes line), not from git history,
because a format-only commit touches every file.

| Rule | Moves to closed/ when |
| --- | --- |
| Never applied | `not-submitted`, no `applied:`, quiet more than 30 days (Roy's standing rule) |
| Gated out or closed | `not-submitted` with `fit_gates: 0` or a verified "Posting closed" Notes line, quiet more than 14 days |
| Dropped | `dropped`, quiet more than 30 days |
| Rejected | `rejected`, quiet more than 90 days (kept a quarter for re-applying to the same company) |
| Dead lead | lead `status: dead`, quiet more than 60 days |

Never moved, whatever the age:
- `submitted`, `in-review`, `interview`, `offer` roles;
- any file with a `contact:`, a referral or referrer in its Notes, or a lead pointing at it
  (`linked_application:`) - Roy's standing rule from 15.12;
- any file named in an open QUESTIONS.md line;
- a lead linked to an active application.
CV PDFs in `cvs/` are never moved or deleted: they are the record of what was sent.

The cleanup runs only from `scripts/cleanup.py`, so every agent applies the same rules.
