# Decision log — Audio & MIDI integration

Newest at the bottom. Justin's words quoted exactly. Open questions stay open until he answers; silence is not approval.

| id | date | decision | Justin's words |
|---|---|---|---|
| S1 | 16 Dec 2026 | Commission brief received as a pasted file (saved as COMMISSION-BRIEF.md, with ChatGPT's covering lines). Release A audit done by reading `main` at b678bf7 and public documentation; framework v1 written. Nothing built, no app file changed. One Claude session (claude-fable-5-2), self-check by reading; no subagents, no tests, no hardware. | (brief pasted without comment) |
| D1 | 16 Dec 2026 | A1–A7 answered, all with the recommendation: A1 probe first; A2 probe as a separate test page, not in the live app; A3 a separate "Record dry input" switch; A4 Release B is EXP 0.3.42 Input (the paused meter takes the next free number when it resumes); A5 the Console I/O preset counts as a pass if that is what the probe shows; A6 this commission before the paused latency meter; A7 Opus builds engines, Fable does the look and the independent check, ChatGPT review through REVIEWS.md after each release. | "My answers to A1–A7: all yes, go with every recommendation. Then build Release A1, the probe." |
| D2 | 16 Dec 2026 | Release A1 built: Audio probe 1 at `probe/` on `audio-midi` (spec, results and Justin's checklist in release-a1-probe.md). No app file changed; nothing on `main`. Built in the main chat on Fable (claude-fable-5-2), not by an Opus agent: the probe is a small test page with no engine in it. Named here because A7 routes engines to Opus. Independent check by a separate Fable agent: first verdict NOT READY (F1: a browser's silent stereo stand-in could be reported as "2 channels arrived"); F1–F7 fixed; re-check verdict in release-a1-probe.md section 6. | (covered by D1) |
| D3 | 16 Dec 2026 | Order and name changed by Justin's answer to the Mixer returns framework (its M6): EXP 0.3.42 goes to Mixer returns, built now while this commission waits for the probe reports. Release B becomes **EXP 0.3.43 Input**. This amends A4 and, for this one build, A6. See `reviews/spec-mixer-returns/LOG.md` D1 on branch `mixer-returns`. | "all yes" (to M1–M7) |

## Open questions

| id | raised | question | status |
|---|---|---|---|
| A1 | 16 Dec 2026 | Run the probe (what each browser really grants from the Apollo) before any other build? | ANSWERED 16 Dec (D1): yes, as recommended |
| A2 | 16 Dec 2026 | Probe as a separate test page (recommended) or a button inside the live app? | ANSWERED 16 Dec (D1): yes, as recommended |
| A3 | 16 Dec 2026 | Separate "Record dry input" switch (recommended) or dry input always in the master recording? | ANSWERED 16 Dec (D1): yes, as recommended |
| A4 | 16 Dec 2026 | Version name for Release B (EXP 0.3.42 Input?) | ANSWERED 16 Dec (D1): yes, as recommended |
| A5 | 16 Dec 2026 | Is the Console I/O preset route an acceptable pass if Chrome gives only 2 channels? | ANSWERED 16 Dec (D1): yes, as recommended |
| A6 | 16 Dec 2026 | This commission before the paused latency meter? | ANSWERED 16 Dec (D1): yes, as recommended |
| A7 | 16 Dec 2026 | Routing: Opus engines, Fable look and independent check, ChatGPT review after each release? | ANSWERED 16 Dec (D1): yes, as recommended |

| P1 | 16 Dec 2026 | Probe reports from Justin's Mac. **Chrome done 16 Dec** (probe-reports/chrome-mac-2026-12-16.md): the Apollo arrives as 2 channels by every route, so input 4 is not reachable in Chrome without the Console I/O preset. Firefox and Safari still to run (Justin, by hand); iPhone Safari optional. | PART ANSWERED: Chrome in; Firefox and Safari OPEN |
| P2 | 16 Dec 2026 | Does the side-branch link open? First try: Netlify "Site not found" (only `main` was being published). Justin signed in and asked Claude to switch on branch deploys; set to `main` plus `audio-midi` on 16 Dec (Justin: "yeah i'll open it and sign in and you do it"). | ANSWERED 16 Dec: branch deploys on for `audio-midi` |

## Handover (16 Dec 2026, end of the probe chat)

- State: Audio probe 1 is on `audio-midi` at `probe/`. `main` and the live app are untouched. A1–A7 answered (D1).
- Waiting on Justin: P1 (three probe reports) and P2 (does the link open).
- Next step: read the reports, then write Release B's framework (EXP 0.3.42 Input, size M) around what they show, and send it for approval. Opus builds the engine, Fable the look and the independent check, then the ChatGPT review.
- First message for the fresh chat: "Shmung Machine: read CLAUDE.md, REVIEWS.md, USAGE.md and reviews/spec-audio-midi/ (framework-v1.md, release-a1-probe.md and LOG.md) on branch audio-midi. Here are my probe reports: <paste>. Then write the Release B framework."

## Earlier handover (16 Dec 2026, end of the audit chat)

- State: Release A audit and framework v1 are on `audio-midi`. Nothing built; `main` untouched. A1–A7 still OPEN until Justin answers them in his own words.
- Tonight's workaround, working on his rig: C414 moved to Apollo input 2, Chrome, Input bar → Apollo → Channel 2 (dry voice reaches the WAV only with Monitor on).
- Seen on his rig: when the Apollo drops off Thunderbolt (its known habit after sleep), the machine only says "Audio paused · tap a pad or Play" and never names the device. Reconnecting the Apollo fixed it. Evidence for G4; Release B should say the interface has gone and recover when it returns.
- Next step once A1–A7 are answered: Release A1, the probe test page (size S), then Release B (size M). Opus builds, Fable does the look and the independent check.
- First message for the fresh chat: "Shmung Machine: read CLAUDE.md, REVIEWS.md, USAGE.md and reviews/spec-audio-midi/ (framework-v1.md and LOG.md) on branch audio-midi. My answers to A1–A7: <answers>. Then build Release A1, the probe."

## Probe add-on, 17 Dec 2026 (for Controller auto-map, test T1)

- Added to `probe/` section 3 (MIDI): a **Light test** (sends the bottom-left 4×4 pad lights and the Play light to a chosen output, asks "did they light?", switches them off) and a **Controller map** (13 guided steps for the MPK49 and Push 2; the report lists what each control sent, in played order). Asked for by the Controller auto-map framework (`reviews/spec-controller-automap/` on branch `controllers-and-plugin`), approved by Justin 17 Dec.
- No app file changed; nothing on `main`. Built in the main chat on Fable. Self-check only: new test p20, probe file 20/20 in headless Chrome with fake controllers. No independent check (test page, not student-facing). Fakes do not show what a real Push 2 does: that is what Justin's run is for.
- Waiting on Justin: run the Light test and the Controller map in Chrome and paste the report.
