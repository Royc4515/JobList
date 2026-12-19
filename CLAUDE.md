# CLAUDE.md - Operating guide for the JobList tracker

Roy's job-search tracker. Each role is a Markdown file with YAML frontmatter
under `applications/`; networking contacts live under `leads/`. The README
dashboard is auto-generated - never hand-edit it.

**Read [`WORKFLOW.md`](WORKFLOW.md) first and follow it on every change.** It is the one
format for this repo: layout, the single file template, status values, the dated change
log, CV naming, commit messages, and "check the repo and Gmail before reporting". This
repo is the source of truth: anything learned about a role, contact or CV in a chat or
on a page is written here before it is reported as done.
Other agents work here too: before writing, pull and read the newest entries in
[`ACTIVITY.md`](ACTIVITY.md) and the open [`QUESTIONS.md`](QUESTIONS.md); after writing,
add your ACTIVITY.md entry (WORKFLOW.md, "Agents working together").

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

## How Roy wants me to operate (standing agreement)
- Be autonomous. Open a PR to `main` whenever a batch of work is ready - do NOT
  wait to be asked each time. Reconcile branch work back into `main` so the
  daily automation (below) stays accurate.
- Solve problems end-to-end (broken automation, wrong data, divergence) without
  handing them back unless a real decision needs Roy.
- No em dashes in values written to Roy's Google Sheets; use a plain hyphen.
- Only mark a role `submitted` with real evidence (a confirmation email) or
  Roy's explicit confirmation. Otherwise `not-submitted`.

## Shareable "waiting for an answer" page
`python3 scripts/build_waiting_page.py` writes `out/waiting.html` (gitignored): every
submitted / in-review / interview / offer role, grouped by company, public-safe fields
only (no contacts, Gmail notes or fit scores). Roy shares it with people helping him
(e.g. Shay). It is published as the Artifact
https://claude.ai/artifact/UcTjHSXjkpK7GvL8XdkAok - after status changes, rebuild and
republish to that same URL (pass it as `url`) so the shared link stays current.
Each role can carry an optional `blurb:` frontmatter key (1-2 short Hebrew sentences: what
the job/team does and the main tech, from the posting) shown under the role title. It is
public: never put fit scores, contacts, Gmail notes, Roy's gaps or referral status in it.
Roles with no answer after `STALE_DAYS` (50) move to a separate section.
A second section, "עוד לא הוגשו - נמצאו בשבוע האחרון", lists roles Roy still has to
apply to: `status: not-submitted`, `found:` within `RECENT_DAYS` (7) of the build
date (and of the viewing day), `fit_gates > 0`, posting not closed. Public-safe
fields only (company, role, location, `blurb:`, days since found); no fit scores,
contacts or referral info, and no "talked to someone" checkbox there. Write a
`blurb:` for each such role. Each to-apply row also shows Roy's decision aid, from optional
frontmatter: `verdict:` (`strong | apply | long-shot | side`, sorts the list and sets the pill),
`pitch:` (1-2 Hebrew sentences on why it is worth applying - positive, public-safe, no gaps,
scores or referral info) and `salary_est:` (an estimate, marked as one), plus a
"למשרה ולהגשה" button to the posting. The section is hidden when empty. The
per-company "talked to someone there" checkbox lives in the Artifact's db
(`contacts/<company_key>`, `{talked, company}`), not in the repo; republish without
`capabilities` so the stored declaration (db with a `cvs` rule, user, assets, downloads)
carries over. Run
`python3 scripts/test_build_waiting_page.py` after changing the script.

Applied roles open into a detail card: a stage stepper (submitted / in review / interview /
offer), dates, the posting button, the CV, and a "כדאי לדבר עם מישהו?" box with a
rule-based hint (stage, days waiting, follow-up date) plus the "talked to someone" switch.
Two more db collections back it: `progress/<role id>` (`{status, note, date, company, role}`,
read by all viewers, written by editors - Roy updates a stage from the page) and
`advice/<company_key>` (`{who, how}`, read and written by editors only: named contacts and
the ask, never shown to Shay or other viewers) and `private/<role id>` (`{links: [{label, url}]}`, editors
only: home-assignment, test or interview-invite links for an advanced stage, added from the page or
by a session; plus `interview: {when, with, format, where}` - the scheduled interview, shown as a
card with "הוספה ליומן Google" and Outlook links (artifact downloads cannot save .ics), and as a date badge on the row; saving it also
moves the role's `progress` to interview). A role whose notes name a `prep/<dir>/` kit gets a public "ערכת הכנה" button. The
role id is the application file stem.
At the start of a session, list `progress` and copy any newer stage into the matching
`applications/*.md` (status + dated note), then rebuild and republish. Keep `advice` current
from `leads/network-map.md` when contacts change. Publishing with new `capabilities` must
restate the whole set: assets, db rules (cvs, progress, advice, private), downloads, user.

Tailored CV per role: every role on the page has a download button for the CV Roy sent
(or will send) there. The page reads `cvs/<cv>` = `{asset, file, updated}` from the
Artifact's db, where `<cv>` is the `Roy_Carmelli_CV...` name in the role's `cv_version:`
(roles that sent the same file share it) or `role-<file stem>` when `cv_version` names no
file. The PDF lives only in the Artifact's asset store (CVs carry Roy's phone and email;
this repo is public). Only editors (Roy) can add or replace one: on the page, the
"העלאת קו״ח (PDF)" button under a role, or from a session: upload with the Artifact tool
(`asset: true`) and write the `cvs` doc with ArtifactData. Keep `cv_version:` set to the
exact file name on every application.
The page header also has "current general CV" buttons: `cvs/Roy_Carmelli_CV` (English) and
`cvs/Roy_Carmelli_CV_HE` (Hebrew). Whenever a general CV changes, upload the new PDF and point
that doc at it (Drive: `Roy_Carmelli_CV.pdf` / `Roy_Carmelli_CV_HE.pdf`). Never overwrite `cvs/Roy_Carmelli_CV_General` - that is the June file
roles marked `cv_version: General` actually received.

## CV emphasis (Roy's method, 2026-11-26)
Every CV, General or tailored, goes through `scripts/style_cv.py` after `scripts/tailor_cv.py`.
Read `CV_EMPHASIS.md` first. Emphasis is a scale (body / soft / strong / links, plus size and italic as modifiers), not
yes-or-no; no font changes inside running text.
Critique every candidate phrase and give a reason before choosing its level and exact words.
Write the per-role decisions to `cv_emphasis/<Variant>.json` and copy the table into the
submission package. Formatting only - never change wording to make emphasis fit.

## Stage alerts (Roy's standing request, 2026-10-12)
Whenever an active process moves (a person replies, an interview/call is proposed, a test
or coding sample arrives, documents are requested, an offer, a rejection), tell Roy in a
way he cannot miss: open the reply with a line starting "🚨 התקדמות בתהליך" naming the
company, what happened, the deadline and his next step - before anything else - and send a
push notification (PushNotification) when the session supports it. Plain "we received your
application" confirmations are not alerts. The cloud Routine "JobList stage alerts"
(trig_013xvagu9mCPJwkejzkXQk5R, every 2 hours 07:00-23:00 Israel time) does the same from
Gmail with push + email; it labels what it reported `JobList-alerted` so nothing repeats.
It needs the Gmail connector attached in the claude.ai Routines UI - the trigger API
cannot attach connectors.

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
scheduled, and link it from the application file. Public repo: no phone, ID, CVs here.

## "Next interview" prep page (Roy's standing request, 2026-12-08)
One permanent Artifact, https://claude.ai/artifact/Rud3Wxf5sMd81jkgBpRu7z, always shows the
prep sheet for Roy's NEXT interview: countdown, run sheet of the call, 30-second pitch, stories,
likely questions, who he meets, what to ask, don'ts, a pre-call checklist and practice prompts.
Source: `prep/next-interview.html` - only the `DATA` block at the top changes. Whenever an
interview is scheduled, confirmed, moved or done, rewrite that block for the nearest upcoming
interview (from its `prep/<dir>/` kit and the actual invite) and republish to the same URL. Public
repo: same rules as `prep/` (no phone, ID, CV).

## Referral routing
For every role Roy may apply to, check `leads/network-map.md` and say which contact to go
through (named contact at the company, else Tomer / Shay / Amir) before suggesting a cold
application. Keep the map current when Roy shares new contacts or a contact's job changes.

## Determining application status from Gmail
A confirmation email ("we received your application", "your application was
sent to X") means submitted - use its date. Job-board digests (Alljobs,
SecretHunter, LinkedIn "jobs similar to" / "is hiring") are NOT applications;
never mark those submitted.

## Automation
A daily Routine "Daily JobList Gmail Sweep" (05:00 UTC) scans Gmail and commits
straight to `main`. It clones/pushes `Royc4515/JobList` (exact casing matters -
the git proxy allowlist is case-sensitive).

If it reports "not in this session's authorized repository set" (HTTP 403), the
cause is the Routine's environment, not the casing. Push access comes only from
a repository attached to the Routine, or from the `add_repo` tool. A Routine
created by an agent through the trigger API, with no repository and no
environment, runs in the Cowork-scheduled environment. That environment has no
`add_repo` and gets no GitHub credential (diagnosed 2026-10-01; last successful
push 2026-08-04). The fix is in the claude.ai Routines UI: the Routine needs
`Royc4515/JobList` selected as its repository, a cloud environment, and the Gmail
connector. The trigger API cannot attach repositories or connectors.
</content>

## Local agents (run on Roy's computer)
`.claude/commands/job-hunt.md` is the manager: one full search pass. It delegates to
the sub-agents in `.claude/agents/` - careers-scanner, whatsapp-scout, linkedin-scout,
fit-reviewer, and tracker-keeper (the only one that writes to the repo). All of them
read `PROFILE.md` for Roy's targets and hard gates. The two browser scouts need the
Claude in Chrome extension and are strictly read-only.

Run once with `/job-hunt`. `/apply` submits the roles Roy approved in
`submissions/` (tailored CVs via `scripts/tailor_cv.py`; CV files stay out of the repo,
which is public) and waits for Roy's "שלח" before every submit. To run it on a schedule on Roy's computer, create a
**local Routine** in the Desktop app (Code tab -> Routines -> New routine -> Local):
it needs the app running and the computer awake, but no open session. Anything that
must run while the computer is off belongs in a cloud Routine instead - the browser
scouts cannot run there.
