# Latency meter (EXP 0.3.41 Meter): pause note

Paused 8 Dec 2026 on Justin's request: he wants a UI change (Daybreak input bar) done first.
Builder: Claude (Opus, agent). All checks below are **self-checks**. No independent check has been run. Nothing is on `main`.

- Branch: `latency-meter`
- Commits: `649972a` (meter core), `bda6d21` (tests, work in progress), then the commit that adds this note.
- Test results come from the run on `649972a` plus the uncommitted test files, which were committed unchanged as `bda6d21`.

## Done (built and committed)

- **Meter core in `index.html`.** One fixed-size ring of the last 50 hits for each path: on-screen pads, computer keyboard, MIDI pads, MIDI keys, synth keys and sampling keys. MIDI is split into two rows, pads and keys.
  - Each hit records three parts: input delay, our processing, and the browser audio estimate.
  - A hit that has to wake the audio engine is not counted.
  - On the hit path the meter only takes two `performance.now()` readings and writes into the ring. The statistics (median, slowest 5%, worst) and any screen updates happen only on an animation frame, and only while the fold is open.
  - "Not reported" is shown when the browser gives no output delay, or when an event has no time stamp. The meter never shows a made-up number in those cases.
- **Fold.** The existing "Latency details" fold now holds:
  - a line showing cross-origin isolation, measured timer precision and audio settings
  - a table of statistics for each path
  - the **Copy report** button. It uses the Clipboard API. If the browser refuses, the report appears in a visible text box with a message. The app never uses a browser pop-up.
  - the **Tap test** button. It plays five clicks and records them alongside the microphone on one clock, using its own small recorder that is removed afterwards. It is labelled as a speaker-to-microphone round trip. It asks for the microphone only when pressed, refuses to run while the machine is playing, and shows in-page messages when the microphone is refused or no click is heard. On iPhone it switches the audio session to play-and-record during the test, then switches it back. Daybreak's capture path is not touched.
  - The fold stays closed by default. The markup is plain, with `.latency-meter*` hooks and minimal CSS left for the design pass.
- **Read-only hook `window.ShmungLatencyMeter`.** It offers `snapshot`, `reportText`, `setEnabled` and `costPerHitMs`. The test kit uses it.
- **Guide.** The "It feels late" line now mentions the meter, Copy report and Tap test.
- **Version.** EXP 0.3.41 Meter in the title, description, header, footer, `SHMUNG_VERSION`, `sw.js` (comment and cache name) and `VERSION` in `tests/run.py`. `preview/` is untouched (still 0.3.33). This matches 0.3.40, which also left it alone.
- **Test kit.**
  - `tests/instrument.js` changes:
    - MIDI messages now carry a time stamp, as in a real browser. `T.midiRaw` sends one without a stamp.
    - New switches: `noOutputLatency`, `denyMic`, and `fakeLoopback`. With `fakeLoopback`, the speaker output is fed into a fake microphone after a delay the test sets.
  - `tests/run.py` changes:
    - a cross-origin-isolated test server
    - a `meter` option on `timing_run`
    - tests m1 to m8

## Test results so far (self-check, targeted run, headless Chrome)

| test | result |
|---|---|
| m1 pads | PASS: input delay 2.5 / 4.3 / 6.8 ms, processing 0.2 / 0.3 / 0.4 ms, browser audio 40 ms (median / slowest 5% / worst) |
| m2 MIDI | PASS: 12 pad notes and 8 key notes each went into their own statistics. Processing: pads 0.45 / 1.2 / 1.2 ms, keys 0.4 / 4.6 / 4.6 ms |
| m3 keys | **FAIL**: a test bug, not an app fault. The selector for the computer-keyboard button found nothing. |
| m4 no side effects | **NOT RUN** |
| m5 report text | **FAIL**: a test bug. The step that reads the clipboard back was refused in headless Chrome. The app's own copy step was not shown to fail. |
| m6 not reported | PASS |
| m7 isolation flag | PASS: isolated yes, timer about 0.005 ms; plain no, timer about 0.100 ms |
| m8 tap test | PASS: 120 ms injected was found as +119.9 ms; 33.3 ms as +31.7 ms. The fake stream plumbing on its own reads 22.7 ms. |

In a quick probe, one recorded hit cost about 0.5 µs at normal speed. This has not yet been measured under 4× slowdown or during play; that is test m4.

## Half-done

- **m3:** find the right selector for the computer-keyboard target button (it may sit in a closed menu, or use another attribute), then re-run.
- **m5:** read the report from the text box or the in-page report instead of `clipboard.readText`, or wait until the page has focus.
- **m8:** the 33.3 ms case read 31.7 ms, an error of 1.6 ms, inside the 2 ms tolerance. The 2 ms tolerance may be tight; it needs a few repeat runs to confirm it is stable.

## Not started

- Running m4: the A1 and B3 timing set-ups with the meter off and on, at normal speed and 4× slowdown. This takes about 6 to 7 minutes.
- The full suite run (`REPORT_BATCH=latency-meter`).
- `BUILD-REPORT.md` with the desktop baseline per path.
- The independent check.
- Updates to `LOG.md`, `USAGE.md` and `REVIEWS.md`.
- Screenshots or a preview for Justin.

## Findings noticed, not fixed

- When the browser reports no output delay, the older top readout "Browser audio" still shows the base latency alone (≈10 ms in the test). The new meter says "not reported" for the same situation. The two disagree.
- On every MIDI note-on, `handleMidi` waits for `initAudio()`, even when the engine is already running. That wait runs `refreshPadLatencyDiagnostic` and `syncAudioStatus`, which write to the page, before the note plays. This is a candidate for step 3, the MIDI fast path. The meter's MIDI processing figure includes this time.
- The existing `reportPadLatency` updates the page on an animation frame after every pad hit, even when the fold is closed. It was left unchanged.
- The stylus/performance surfaces on the Synth and Sampler pages, and dragging along the keys (glissando), are not measured. Only the first press of a key is.
- The tap test sends the click straight to the speakers. It skips the master effects chain, so any delay that chain adds is not included.
- `preview/` is still at 0.3.33.
- The git remote reports that the repository has moved to `shmungfroi/the-shmung-machine`.
