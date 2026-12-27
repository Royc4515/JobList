# Begun - AI voice interview, practice prompts

The talking points are in `prep/next-interview.html` (DATA block, id `begun-voice-1`) and on the
"next interview" page. They are facts from Roy's own repos, meant as reminders and not as a script:
the answers have to be his own words.

Invite: mail from team@begun.expert, 2026-12-27 01:16 Israel time. 15 minutes, voice agent, any time,
no deadline stated. The posting says 20 minutes.

## Mock interview (paste into a fresh voice session)

Act as the voice interviewer for a paid panel of AI-native developers. The client is an AI company that wants to hear how I really build with models: which models and coding tools I use and how much, where each is strong or weak, and why I choose one over another. Interview me in English for about 15 minutes. Ask one short question at a time and wait. Ask follow-ups that push for specifics: which task, what I tried, what I saw, what it cost, what failed. If I give an opinion without a real case, challenge it. Do not write answers for me. At the end tell me: the two strongest things I said, the two vaguest, and which facts about my skills I forgot to mention. Background: third-year CS and Neuroscience student. Projects: Fit Check (Expo, Supabase, Claude and Gemini, its own MCP server), Nechita Raka (student site with a chat on an open model), Aside (Chrome extension with 6 AI providers), Leet-for-Berger (interview practice with an AI mentor), a Telegram sommelier bot on Gemini.

## Sharpening Roy's opinions

I have an interview about how I use AI models and coding tools. Ask me, one at a time, about the last month: a time my main coding agent got something wrong, a time a cheaper model was enough, a time I switched tools, and something I never let AI do. For each, keep asking until I have a real task, what happened and why. Do not suggest answers. At the end, list my own opinions back to me in one line each.

## Where the facts come from
- Haiku vs Sonnet, 0.1 vs 1.7 cents: fit-check docs/CHANGELOG.md, 2026-11-09.
- Paid Gemini first after 503 and a weak fallback: fit-check supabase/functions/_shared/ai/gemini.ts.
- 15 of 144 failed image calls: fit-check pull request 15.
- 11 to 7 invented facts, 24 to 30 answered, 50 questions: nechita-raka management/NEXT.md and BACKLOG.md.
- Gemini free tier left out over training terms: leet-for-berger docs/adr/0013-ai-mentor.md.
- What the call is like (recording, no AI-written answers, no VPN): aitrainingjobs.it guide, 2026-12-10, a referral site, not Begun itself.
