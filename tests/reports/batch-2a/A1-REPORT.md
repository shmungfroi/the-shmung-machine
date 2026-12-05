# A1 — slow-laptop dropouts: report

Built by: Claude (Opus agent). All checks below are **self-checks** by the builder. No independent check has been run yet (the spec plans one Fable check after A2 and A3).
Branch `batch-2`. Version string not changed (still EXP 0.3.34 Corrections).

## What was wrong

The sequencer decides which hits to play a moment ahead of time, then hands them to the audio engine, which plays them exactly on time. It did this on a 25 ms timer that shares the main thread with everything that draws the screen, and it only worked **0.1 s ahead**.

On a slow machine (tested as 4× CPU slowdown) that timer was regularly woken 100–125 ms late, because the main thread was busy with screen redraws. The biggest single cost was the Daybreak "Inside the echoes" picture: about 26–32 ms of drawing per frame at 4×, plus a forced restyle and re-measure of the page on every frame. Pad flashes and the playhead add a little more.

So the 0.1 s queue had almost no spare time: at 4× the closest hit was handed over only **6 ms** before it was due. Whenever a redraw held things up for more than about 0.15 s, the catch-up code jumped forward to the next step and **dropped** the hits it had missed. Autosave was not the cause. It never lined up with a miss, and misses happened with autosave off as well.

## What changed (index.html only; no change to sound, swing or pad response)

1. **Deeper, self-adjusting queue.** The sequencer now works 0.2 s ahead. If it notices it is being woken late, it goes deeper by itself, up to 0.5 s, then relaxes after 8 s of smooth running. Hits still play at exactly the same times.
2. **Catch-up keeps every hit it still can.** A step is only skipped if even its swung time is more than 50 ms gone. Before, every step more than 50 ms overdue was thrown away, even swung ones that could still play on time. A big jump (e.g. the laptop waking from sleep) still rejoins the grid cleanly.
3. **Keeping the feel with a deeper queue:**
   - **Stop** silences every hit already queued, as before (now tested).
   - **Tempo or metre change while playing** cancels queued hits from the old grid, so nothing doubles. Before, up to 0.025 s of old-grid hits could overlap the new grid.
   - **Choke groups** cut the other pad at the moment the new hit sounds. Before, a sequenced hit cut its partner as soon as it was queued, which was **58–78 ms early** at 220 BPM (measured on the old code). That was an existing fault, and it would have got worse with a deeper queue. Now it lands on the beat. *This is the one audible difference: open/closed hi-hat chokes now cut on time instead of slightly early.*
   - **Metronome** queues to the same depth. Its queued clicks are now cancelled on Stop and on realign, so no stray click sounds after Stop.

Not done, and why:
- A Worker-driven timer would not help here. Its tick still has to do its work on the main thread, so a long redraw still delays it. It would only matter for background tabs, and Chrome doesn't slow down tabs that are playing sound.
- An AudioWorklet clock would mean rewriting how every sound starts, which is out of scope.
- The echo picture's cost was left alone because A2 redesigns it. **For A2:** read the Look colours once (not every frame), don't measure the canvas every frame, and keep its drawing small. A1's timing test will catch it if not.

## Numbers before and after

| condition | before (e114803) | after |
|---|---|---|
| Earlier batch 1 runs, 4× | 2/1932 and 3/1936 missed | — |
| 4×, no Daybreak, autosave off, 30 s | **1 missed** (242/243) | 0 missed, 0 late (243/243) |
| 4×, Daybreak running + autosave, 3 × 60 s | 0 missed, but closest hit only **6 ms** from being lost | — |
| 6× (stress, beyond the spec), Daybreak + autosave, 2 × 40 s | **2 and 9 missed** (633/644) | **0 missed, 0 late** (649/649), closest hit 43 ms spare, even with a 236 ms stall |
| Acceptance test: Daybreak + autosave + live MIDI recording, 3 runs × 40 s each | — | **normal: 966/966; 4×: 969/969; 0 missed, 0 late** (suite run at fafc894, 29/29 PASS) |
| Usual spare time per hit | about 80 ms | about 180–200 ms |

Full results with the commit: `tests/reports/batch-2a/RESULTS.md` (tables at the bottom), raw data in `timing.json` and `timing-a1.json`.

## New tests (tests/run.py)

- `a1.no_missed_or_late_hits_slow_machine_daybreak`: Daybreak on live input with its page on screen, pattern playing, autosave every 2 s, live MIDI recording; 3 runs at normal speed and 3 at 4×; every run must be 0 missed and 0 late.
- `a1.queued_hits_stop_choke_and_tempo_change`: queued hits are silenced by Stop; a choke cuts on the beat, not before (this test **fails on the old code**: 6 hits cut 58–78 ms early); three tempo changes while playing double nothing.
- Test-only additions: the instrument now records sound stops, timer gaps and (A1 runs only) long frames. Reports now go to `tests/reports/batch-2a/` (`REPORT_BATCH=` to change).

## Trade-off to know about

A step switched on or off, or a pad muted, in the next 0.2 s of the bar takes effect from the next time round. Before, that window was 0.1 s. On a struggling machine it can be up to 0.5 s. Live recording still avoids double hits; its existing tests pass.

## What couldn't be tested

- A real slow laptop, Chromebook, iPad or phone. 4× and 6× CPU slowdown in headless Chrome stand in for them.
- Safari and Firefox.
- Real audio output: the test reads the exact times sounds were handed to the audio engine, not the speakers.
- The sampler and synth in **mono** mode, which still start sequenced notes on a main-thread timer at the hit time. On a slow machine those can still land late. They aren't in the timing test (the default kit uses pads).
- The metronome under slowdown (not measured; same queue depth now).
- A background tab or a sleeping laptop.

## Self-check note

The first full-suite run on this branch failed one existing batch-1 check (`b3.timing…`): "1 long main-thread task contained a save", at 4× with 0 missed and 0 late. The cause was the new long-frame recorder in the test instrument, which added main-thread work. It now runs only in the A1 runs, and B3 passes again (6 runs, 0/0).
