# Batch 2a — spec (approved)

Approved: Justin, 6 Dec 2026, "go" to all four recommendations in BATCH-2-FRAMEWORK.md (LOG D10).
Base: EXP 0.3.34 Corrections. Version after this batch: **EXP 0.3.35 Daybreak**. Branch: `batch-2`. Nothing goes to `main` without Justin's "push".
Order: A1 first (correction, Opus), then A2 + A3 together (design, Fable). One independent check (Fable) after both, then a preview link.

| id | item | acceptance |
|---|---|---|
| A1 (F2.4, correction) | Slow-laptop dropouts: no scheduled hit is missed or late because of screen drawing, timers or autosave, including at 4× CPU slowdown. Fix the cause (e.g. the scheduler's catch-up skipping overdue steps, heavy per-frame drawing such as the echo canvas, layout work in the timer path). Don't change the sound or the feel. | Timing test: normal and 4× slowdown, Daybreak running, pattern playing, autosave on: 0 missed, 0 late, over at least 3 runs. Existing suite still passes. |
| A2 | "Inside the echoes" shows the **real echoes** on basic Daybreak (Character 0 / transform off): a moving picture of the actual returning sound, where each repeat is visible as it happens and fades as it decays, so spacing = delay time and fade = feedback. Hold shows as sustained. Fragment lanes appear only when the transform layers are in use. Fix the squashed canvas (drawn 260 px tall into a 150 px box). Drawing must be cheap (no new dropouts; respects reduced motion; pauses when hidden). | With live input (or the test sound) and the delay running, the display changes with the real signal; changing Time changes the spacing and Feedback changes the fade; no empty lanes in basic mode; A1's timing test still 0/0. |
| A3 | **Essentials first** on Daybreak, one layout for everyone: input and Start at the top; **Time, Feedback, Echo level** as the big three; Character beneath; everything else (transform layers, advanced input, safety detail, extra readouts) inside one "More" fold that remembers whether it was left open. Nothing removed; experienced users can still reach all of it. Must look genuinely designed and belong to every Look — not AI-made. Daybreak only in this batch. | A first-timer sees only the essentials at first; every existing control is still reachable; the fold state persists; screenshots in Garden and one other Look, at laptop and phone size, look intentional. |

Regression: the full suite (27 tests) plus new tests for A1–A3, recorded in tests/reports/batch-2a/RESULTS.md against the commit.

## Build notes — A1 (6 Dec 2026, builder: Opus agent; for the independent check)

- Cause: the sequencer queued only 0.1 s ahead on a main-thread timer; at 4× slowdown screen redraws (mainly the "Inside the echoes" canvas) woke it 100–125 ms late, and stalls over ~0.15 s made the catch-up skip steps. Not autosave.
- Fix (index.html): queue 0.2 s ahead, self-deepening to 0.5 s when the scheduler is woken late; catch-up skips a step only if its swung time is more than 50 ms gone; queued hits cancelled on Stop and on tempo/metre realign; choke groups cut at the new hit's time (the old code cut 58–78 ms early at 220 BPM, an existing fault); metronome uses the same depth and cancels queued clicks on Stop/realign.
- One audible difference: chokes now land on the beat instead of slightly early. Trade-off: step/mute edits in the next 0.2 s (up to 0.5 s on a struggling machine) take effect next time round.
- Not changed: the echo canvas (A2 redesigns it; A2 should cache Look colours and avoid per-frame layout reads). No Worker or AudioWorklet clock (explained in the report).
- Tests: `a1.no_missed_or_late_hits_slow_machine_daybreak`, `a1.queued_hits_stop_choke_and_tempo_change`. Report: tests/reports/batch-2a/A1-REPORT.md; results: tests/reports/batch-2a/RESULTS.md.
