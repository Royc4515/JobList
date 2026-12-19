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
| `cvs/README.md` | Which CV file went to which role (generated) | never by hand |
| `cv_emphasis/<Variant>.json` | Emphasis choices for each tailored CV | agent |
| `prep/<company>-<role>/` | Interview and assignment prep kits | hand or agent |
| `templates/` | The one template for applications and leads | rarely |
| `README.md` | Dashboard between the DASHBOARD markers (generated) | never inside the markers |
| `PROFILE.md`, `CV_EMPHASIS.md` | Targets, hard gates, fit rubric, CV method | Roy |

CV PDFs are not in this repo: it is public and every CV carries Roy's phone and email.
They live on Roy's private CV page (link in `cvs/README.md`). The repo keeps the record
of which file went where (`cv_version:`), and the source that builds them
(`scripts/build_base_cv.py`, `scripts/tailor_cv.py`, `scripts/style_cv.py`, `cv_emphasis/`).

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
5. Status changes also go to the shared waiting page (see CLAUDE.md, "Shareable page").
