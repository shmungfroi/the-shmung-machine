# Decision log — Audio & MIDI integration

Newest at the bottom. Justin's words quoted exactly. Open questions stay open until he answers; silence is not approval.

| id | date | decision | Justin's words |
|---|---|---|---|
| S1 | 16 Dec 2026 | Commission brief received as a pasted file (saved as COMMISSION-BRIEF.md, with ChatGPT's covering lines). Release A audit done by reading `main` at b678bf7 and public documentation; framework v1 written. Nothing built, no app file changed. One Claude session (claude-fable-5-2), self-check by reading; no subagents, no tests, no hardware. | (brief pasted without comment) |

## Open questions

| id | raised | question | status |
|---|---|---|---|
| A1 | 16 Dec 2026 | Run the probe (what each browser really grants from the Apollo) before any other build? | OPEN |
| A2 | 16 Dec 2026 | Probe as a separate test page (recommended) or a button inside the live app? | OPEN |
| A3 | 16 Dec 2026 | Separate "Record dry input" switch (recommended) or dry input always in the master recording? | OPEN |
| A4 | 16 Dec 2026 | Version name for Release B (EXP 0.3.42 Input?) | OPEN |
| A5 | 16 Dec 2026 | Is the Console I/O preset route an acceptable pass if Chrome gives only 2 channels? | OPEN |
| A6 | 16 Dec 2026 | This commission before the paused latency meter? | OPEN |
| A7 | 16 Dec 2026 | Routing: Opus engines, Fable look and independent check, ChatGPT review after each release? | OPEN |

## Handover (16 Dec 2026, end of the audit chat)

- State: Release A audit and framework v1 are on `audio-midi`. Nothing built; `main` untouched. A1–A7 still OPEN until Justin answers them in his own words.
- Tonight's workaround, working on his rig: C414 moved to Apollo input 2, Chrome, Input bar → Apollo → Channel 2 (dry voice reaches the WAV only with Monitor on).
- Seen on his rig: when the Apollo drops off Thunderbolt (its known habit after sleep), the machine only says "Audio paused · tap a pad or Play" and never names the device. Reconnecting the Apollo fixed it. Evidence for G4; Release B should say the interface has gone and recover when it returns.
- Next step once A1–A7 are answered: Release A1, the probe test page (size S), then Release B (size M). Opus builds, Fable does the look and the independent check.
- First message for the fresh chat: "Shmung Machine: read CLAUDE.md, REVIEWS.md, USAGE.md and reviews/spec-audio-midi/ (framework-v1.md and LOG.md) on branch audio-midi. My answers to A1–A7: <answers>. Then build Release A1, the probe."
