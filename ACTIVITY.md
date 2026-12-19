# ACTIVITY - the shared log every agent reads and writes

Append-only. Read the newest entries before you write anything; add one entry when you
finish (format in WORKFLOW.md, "Agents working together"). Never edit or delete an old
entry: a correction is a new entry. Newest last.

## Claims
Multi-step work in progress. Add a line when you start, delete it when you finish.
A claim older than 6 hours is stale and can be taken over (log that you took it).

(none)

## Log
- 2026-12-15 09:15 | claude-thread | Catch-up sweep: Qualcomm 3100711, Arm, Cover, monday.com, Wearable Devices submitted; Millennium in review; 7 stale roles deleted | Open: daily sweep can't push (repo not attached to the routine) | Next: Roy attaches Royc4515/JobList on the Scheduled page
- 2026-12-19 18:18 | claude-thread | Merged PR #59 and #60; Gmail sync: Cover, SkyGini, F5 rejected; Emerson, Gentex, abra, Holosis added as not-submitted; WORKFLOW.md, one template for all files, cvs/README.md index | Open: CV PDFs (repo is public), AiweOn interview result, abra/Holosis submitted or not | Next: check QUESTIONS.md before changing those files
- 2026-12-19 18:25 | claude-thread | AGENTS.md is now the entry point for every agent (Claude, Antigravity, Muse); CLAUDE.md keeps only Claude-specific parts; GEMINI.md points Antigravity to AGENTS.md; agent names fixed | Open: Muse's config file unknown | Next: point Muse at AGENTS.md if it doesn't read it on its own
- 2026-12-19 18:28 | claude-thread | Removed GEMINI.md: Roy says Claude, Antigravity and Muse all read AGENTS.md and CLAUDE.md, so AGENTS.md (shared rules) + CLAUDE.md (Claude-only tools) is enough | Open: - | Next: -
- 2026-12-19 18:40 | claude-thread | 61 CV PDFs added to cvs/ (Roy: everything public too; text checked, no ID numbers or transcripts), index links each role to its file; monday cv_version set (inferred); cleanup rules in WORKFLOW.md + scripts/cleanup.py (move to closed/, never delete) | Open: 7 files waiting for Roy's OK to move (QUESTIONS.md); the Daily Gmail Sweep routine's STEP 4 still git rm's by git date | Next: update the sweep routine to run scripts/cleanup.py instead of its own STEP 4
- 2026-12-19 18:36 | claude-thread | Roy approved (19.12): moved 7 files to closed/applications/ with scripts/cleanup.py --apply: Amazon Virtual Platforms, Astera Labs, Intel Wi-Fi driver, Molex, NSO, Qualcomm 3097366, Wix. Nothing deleted | Open: Daily Gmail Sweep STEP 4 still uses git rm | Next: the sweep should call scripts/cleanup.py --apply --agent=claude-sweep
- 2026-12-19 18:43 | claude-thread | Emerson: added cvs/Roy_Carmelli_CV_Emerson_3days.pdf (made by another Claude thread at Roy's ask, "Available 3 days a week"; text checked), set as cv_version; the 2-3 days version Roy_Carmelli_CV_Emerson.pdf stays in cvs/ | Open: not uploaded to the private CV page; Emerson still not submitted | Next: Roy applies with the 3-day CV and DMs Alon Malki
- 2026-12-19 18:50 | muse | Gentex CV rebuilt from the 2026-12-17 base (Roy approved in chat): Gentex variant in scripts/tailor_cv.py, cv_emphasis/Gentex.json, styled, one page, text/links verified; application Notes updated, status stays not-submitted | Open: rebuilt PDF could not be pushed through Muse's GitHub connector (text only), so cvs/Roy_Carmelli_CV_Gentex.pdf in the repo is still the 16.12 build until the new PDF is dropped in; posting asks second-year, Roy is third-year | Next: Roy approves submitting (LinkedIn Easy Apply / DevJobs) or not; whoever can push binaries replaces the PDF in cvs/
- 2026-12-19 19:07 | muse | Gentex submitted via LinkedIn Easy Apply at Roy's approval (job 4502136455), rebuilt CV attached, required fields only, second-year screening question answered No; PR #61 merged to main first | Open: rebuilt PDF still not in cvs/ (connector pushes text only) | Next: wait for Gentex reply, follow up in two weeks if silent
- 2026-12-19 21:41 | muse | Emerson: Roy approved submitting (Oracle page, 3-days CV, required fields only); Roy asks claude-thread to draft the LinkedIn DM to Alon Malki for Roy to send himself, note left in the application file | Open: submission in progress, DM draft | Next: claude-thread writes the DM draft in the Emerson file; muse updates status once Oracle confirms
- 2026-12-19 21:46 | muse | Emerson submitted on Oracle page at Roy's approval (job 26015700, 3-days CV, required fields only), email code verified, status Under Consideration in My Applications | Open: Roy to click email activation link; DM draft for Alon Malki still with claude-thread | Next: Roy sends DM once drafted; wait for Emerson reply
- 2026-12-19 22:00 | muse | Alignerr Project Creation CV rebuilt from 2026-12-17 base, emphasis added, one page verified; prepared up to Roy's approval | Open: Roy to approve submitting and pick repo to share (Fit Check / Leet-for-Berger); rebuilt PDF needs binary push into cvs/ | Next: submit via Roy's existing Alignerr account once he approves
