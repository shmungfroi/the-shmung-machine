# Independent check: metronome double-click fix (Q4)

- Branch: `fix-metronome-double`
- Commit checked: `f3d6452` (the app change itself is in `72d527e`), compared with `main` at `ac84cbb` (EXP 0.3.37 Daybreak, live)
- Build: EXP 0.3.38 Daybreak
- Checked by: Claude (Fable), independent check. I did not build this fix.
- Date: 7 Dec 2026
- Browser: Google Chrome, headless, on a cloud machine. No real device, no listening by ear.

## Verdict: READY for your "push"

The metronome no longer doubles when tempo or time signature changes while playing. Nothing else in the app was changed, and I found no side effects.

## PASS / FAIL

| # | check | result | evidence |
|---|---|---|---|
| 1 | The app change is only the fix and the version label | PASS | `index.html`: 6 lines changed. Five are the version label (0.3.37 to 0.3.38). One adds a single instruction to the tempo-change restart: cancel metronome clicks that are queued but not yet sounding. `sw.js`: 2 lines, version label only. |
| 2 | The test kit's new "listening" wrapper does not change how the app behaves | PASS | It only writes notes for the test, then hands every call on unchanged and returns the same result. It is never loaded by the app itself (`index.html` and `sw.js` do not mention it). |
| 3 | No doubled click after a tempo or time-signature change | PASS | My own probe (written separately from the builder's test): 292 changes on the fix (124 tempo, 84 time-signature, 84 mixed), 0 doubled clicks, 0 stray clicks left in the restart gap. Same probe on the live 0.3.37 build: 146 changes, 8 doubled clicks (under 30 ms apart) and 23 stray clicks in the restart gap. |
| 4 | Confirmed in the actual sound, not just the schedule | PASS | I recorded what the app sends to the speakers. Fix: every scheduled click is in the recording (551 of 551), no two click sounds closer than 60 ms, and cancelled clicks are silent. Live 0.3.37: 16 pairs of click sounds closer than 60 ms. |
| 5 | Metronome keeps running after the changes | PASS | After every run, 8 of 8 clicks arrived exactly 400 ms apart at 150 BPM (6 runs). |
| 6 | First click after each restart is present | PASS | 292 of 292 restarts had their first click, 75 to 87 ms after the change. |
| 7 | No click that is already sounding gets cut off | PASS | 0 in 292 changes. Only clicks that had not started were cancelled (124 of them). |
| 8 | Metronome OFF during tempo and time-signature changes | PASS | 9 changes while playing: no clicks, pads kept playing, no errors. Turning it on mid-play then off again, then changing tempo: no clicks. Changing tempo while stopped with the metronome armed: no clicks; clicks start on Play. |
| 9 | No clicks after Stop; no console errors | PASS | 0 clicks after Stop and 0 errors in all 8 probe runs. |
| 10 | The new test really fails on the old build | PASS | `q4` run against live 0.3.37 in a separate copy outside the repo: FAIL 4 times out of 4 (doubles 18.6, 27.3, 18.6, 24.4 ms apart). |
| 11 | `q4` on the fix, 6 runs | PASS | 6 of 6 PASS (30 or 31 clicks heard over 24 tempo changes, 3 to 5 queued clicks cancelled, none doubled). |
| 12 | `smoke`, `b9`, `a1.queued` | PASS | 8 of 8 PASS, including the version label test (all say EXP 0.3.38 Daybreak) and the tempo-flam test from the last fix. |

## Findings

### Must
None.

### Should
None.

### Could (neither is caused by this fix; nothing was changed)
- **A quick "tap-tap" is still possible, about 70 to 100 ms apart.** If a click has just sounded when you change tempo, the restart puts its own first click 75 ms after the change. That happened 26 times in 292 changes on the fix (it happens on the live build too). It is how "restart on tempo change" works, not a leftover queued click, and it is far looser than the old 3 to 30 ms double. Whether it bothers you is a listening call.
- **The new `q4` test only counts clicks under 30 ms apart as doubled.** On the old build some stray clicks landed 30 to 65 ms before the restart click, which this test would not flag. On the fix there are none of those (my probe looked for them directly), so this is about the test's reach, not the app.

## What I ran (all of it is an independent check; the builder's own suite run of 37/37 is a self-check and I did not repeat the full suite)
- Read the full difference between this branch and `main` for `index.html`, `sw.js`, `tests/run.py`, `tests/instrument.js`.
- `REPORT_BATCH=scratch python3 tests/run.py q4`, 6 times on the fix; 4 times on the live build in a temporary copy.
- `REPORT_BATCH=scratch python3 tests/run.py smoke b9 a1.queued`, once.
- My own probe, kept outside the repo: twice on the fix (two different random sequences), once on the live build. It tracks each click by its own method and records the real output with the audio engine's sample counter.
- Model used: Claude Fable only. No other agents.

## What I did NOT test
- Real devices: no iPhone, iPad, Android or Safari. Chrome on a cloud machine only.
- Listening by ear. All results are measured from the schedule and from the recorded output level.
- MIDI (tempo or play driven from a MIDI device).
- The full 37-test suite (only `q4`, `smoke`, `b9`, `a1.queued`).
- The Daybreak tab's own tempo and time-signature boxes (they pass straight to the main ones, which I did test).
- Very rapid changes, such as dragging or holding a tempo control. My changes were 150 to 800 ms apart.
- Exporting audio with the metronome included.
- A slowed-down machine (CPU throttling).
