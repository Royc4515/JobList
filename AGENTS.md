# AGENTS.md - rules for every agent working in JobList

Read this first, whatever tool you are: Claude (chat, threads, routines, Claude Code),
Antigravity, Muse, or any other agent Roy gives access. Roy edits by hand too.
Every agent reads both this file and `CLAUDE.md`. The rules for all of you are here and in
[`WORKFLOW.md`](WORKFLOW.md); `CLAUDE.md` holds only the parts tied to Claude's own tools
(shared Artifact pages, alerts, routines). Nothing is written in two places, so they can't drift.

1. Follow [`WORKFLOW.md`](WORKFLOW.md): layout, the one file template, status values,
   the dated change log, CV naming, commit format, "check the repo and Gmail before reporting".
2. Coordinate through the repo (WORKFLOW.md, "Agents working together"): pull and read
   [`ACTIVITY.md`](ACTIVITY.md) and [`QUESTIONS.md`](QUESTIONS.md) before writing; claim
   multi-step work; add your ACTIVITY.md entry when you finish.
3. Sign every ACTIVITY.md entry with your agent name: `claude-sweep`, `claude-ranking`,
   `claude-thread`, `claude-local`, `antigravity`, `muse`, or `roy`.
4. Never delete a role, lead or CV. Old files move to `closed/` only through
   `scripts/cleanup.py` (WORKFLOW.md, "Cleanup and retention"); hard deletes are Roy's call.
5. The repo is public. CV PDFs go in `cvs/` (Roy's decision, 2026-12-19: his own phone and email in them are fine). Never put an ID number, a transcript or grade sheet, or anyone else's phone number in the repo; check a PDF's text before committing it.

## Workflow for any change
1. Add/edit the relevant `applications/*.md` or `leads/*.md` file.
   - New application: copy `templates/application.md`, filename kebab-case
     `<company>-<role>.md`.
   - New lead: copy `templates/lead.md`.
2. Run `python3 scripts/build_dashboard.py`: it normalizes every file to the template,
   regenerates the README dashboard and `cvs/README.md`.
3. Commit and push, message `[status|lead|cv|prep|dashboard|tooling] <company> - <what changed>`.

## Frontmatter rules
- `status` allowed values ONLY: `not-submitted | submitted | in-review |
  interview | offer | rejected | dropped`. `dropped` means Roy chose
  not to apply (usually a failed hard gate); add a dated note saying why.
- `applied` / `follow_up`: ISO date (e.g. 2026-08-09) or empty.
- `found:` (optional): ISO date the posting was first found. Set it on every new
  find (the day it is added). Only the waiting page reads it; roles without it
  never appear in its "not submitted yet" section.
- Set `gmail:` to a one-line status summary. Hebrew is fine in `gmail:` and
  `## Notes`.
- Fit score: `fit_role`, `fit_stack`, `fit_gates`, `fit_path` are integers 0-10
  (rubric in `PROFILE.md`), plus a one-line `fit_note`. `fit_gates: 0` means a hard
  gate failed. The dashboard computes the total and ranks the "Next to submit"
  queue - never store a total. Run `python3 scripts/test_build_dashboard.py` after
  changing the dashboard script.
- Closed postings: a dated note line `YYYY-MM-DD - Posting closed ...` (or `... -
  Posting no longer live ...`) in the body takes a not-submitted role out of the
  ranking into the dashboard's "Posting closed" list; the waiting page also drops a
  waiting role whose notes mention it. Write that phrase only when the closure is
  verified; for a hedge ("not on the board") use other words.

## How Roy wants agents to operate (standing agreement)
- Be autonomous. Open a PR to `main` whenever a batch of work is ready - do NOT
  wait to be asked each time. Reconcile branch work back into `main` so the
  daily automation (below) stays accurate.
- Solve problems end-to-end (broken automation, wrong data, divergence) without
  handing them back unless a real decision needs Roy.
- No em dashes in values written to Roy's Google Sheets; use a plain hyphen.
- Only mark a role `submitted` with real evidence (a confirmation email) or
  Roy's explicit confirmation. Otherwise `not-submitted`.

## CV emphasis (Roy's method, 2026-11-26)
Every CV, General or tailored, goes through `scripts/style_cv.py` after `scripts/tailor_cv.py`.
Read `CV_EMPHASIS.md` first. Emphasis is a scale (body / soft / strong / links, plus size and italic as modifiers), not
yes-or-no; no font changes inside running text.
Critique every candidate phrase and give a reason before choosing its level and exact words.
Write the per-role decisions to `cv_emphasis/<Variant>.json` and copy the table into the
submission package. Formatting only - never change wording to make emphasis fit.

## Interview prep - verify who the meeting is with
Before preparing Roy for any interview or call, read the actual invite: the scheduling /
"Interview confirmation" email (e.g. Comeet scheduler@comeet-notifications.com), its .ics
attachment, or the calendar event. Take the interviewer's name, title, format (online /
on-site, link or address) and time from there - never assume the recruiter who scheduled
it is the interviewer (2026-10-13: GrowthSpace was prepped as "with Nelly", but the invite
said Avi Zadok, ExpertX Implementation Lead). Record the interviewer in the application file.

## Prep kits (`prep/`)
Every interview, coding test or home assignment gets a folder `prep/<company>-<role>/`
(see `prep/README.md`): a research / mock-interview prompt, one-page notes for the call, a
debrief afterwards, and a system prompt for a practice session (tutor or coach) that Roy can
paste into a fresh Claude / Gemini session. Create or update the kit as soon as a stage is
scheduled, and link it from the application file. Public repo: no ID numbers or transcripts here.

## Referral routing
For every role Roy may apply to, check `leads/network-map.md` and say which contact to go
through (named contact at the company, else Tomer / Shay / Amir) before suggesting a cold
application. Keep the map current when Roy shares new contacts or a contact's job changes.

## Determining application status from Gmail
A confirmation email ("we received your application", "your application was
sent to X") means submitted - use its date. Job-board digests (Alljobs,
SecretHunter, LinkedIn "jobs similar to" / "is hiring") are NOT applications;
never mark those submitted.
