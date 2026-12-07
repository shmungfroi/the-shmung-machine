# Independent check: tempo-change flam fix (EXP 0.3.37 Daybreak)

- Branch checked: `fix-tempo-flam`, commit `27daf13` (the fix itself is commit `00b1fe4`), compared with `main` at `62ba04b` (EXP 0.3.36 Daybreak)
- Checked by: Claude (Fable), independent check. I did not build this fix.
- Date: 7 Dec 2026
- Browser: Google Chrome, headless, on a cloud Linux machine, driven by Playwright
- I changed no app file. The only file I added is this report. (`tests/reports/scratch/` holds throwaway test output and is not part of the branch.)

## Verdict: READY for Justin's "push"

The fix does what it says, nothing else in the app changed, and I found nothing it breaks. Two Should items are listed below. Neither is caused by this fix and neither needs to hold it up.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| 1a | The fix does what it says | PASS | One line added in the restart-after-tempo-change routine: it now also cancels hits already queued for the 75 ms before the restart. My own probe (not the builder's test): old build, 40 tempo changes while playing gave 14 doubled hits (same pad twice within 30 ms). New build: 80 tempo changes, 0 doubled hits, and none within 50 ms either. |
| 1b | Nothing else changed in the app | PASS | Compared the two builds with the version number evened out: exactly one line of `index.html` differs (the fix). `sw.js` and `tests/run.py` differ only in the version label. No "0.3.36" left anywhere in the app files. |
| 2a | Time-signature change while playing (uses the same restart) | PASS | 24 changes between 3/4, 4/4 and 5/4 while playing: 0 doubled hits, 0 sounds cut. |
| 2b | Does it cut a sound that is already playing? | PASS | 134 tempo and time-signature changes: 0 sounds that had already started were stopped by the change. Synth notes: 0 already-started notes released by the change. |
| 2c | Synth notes queued before the restart | PASS | Old build: all 42 synth notes queued in the 75 ms window were left to play into the restart. New build: all 40 were cancelled. So the fix covers synth and sampler notes as well as pads. |
| 2d | Does it drop a hit a player would expect to hear? | PASS, with a note | At most one hit per pad is dropped in the 75 ms before the pattern restarts (most I saw: 2 hits in one change, on two different pads). The pattern restarts from step 1 straight after, so this is heard as a clean restart, not a missing beat. The longest silence around a restart did not grow (222 ms before and after the fix, at the slowest tempo). Mono synth and sampler notes were already dropped in this window before the fix, so pads now behave the same way. |
| 2e | Is the 5 ms margin safe? | PASS, with a note | Hits due in the next 5 ms are left alone and play in full. Hits due 5 to 10 ms ahead can sound as a very short faded tick (under 5 ms, fading out); anything later is silent. This is the same fade the Stop button already uses, and it sits 60 to 80 ms before the restart, so it is not a flam. See Could 1. |
| 3 | `a1.queued` test, repeated | 7 of 8 PASS | The tempo-change part never failed (it was a coin flip before the fix). The one failure was a different message, "1 of 7 hits queued after Stop still sound", from the Stop part of the test, which this fix does not touch. See Should 2. |
| 4 | `smoke`, `b9`, `a1.no_missed` | 8 of 8 PASS | Six smoke tests pass; every version label says EXP 0.3.37 Daybreak; slow-machine timing: 966/966 steps at normal speed and 970/970 at 4x slowdown, 0 missed, 0 late. |

## Findings

No Must findings.

### Should 1: the metronome click still doubles on a tempo change (not caused by this fix)

With the metronome on, changing tempo while playing can give two clicks very close together. I measured it on both builds: 11 doubled clicks in 30 tempo changes on the old build, 11 in 30 on the new one (gaps from 3 to 50 ms). The cause is the same as the pad flam: a click already queued just before the restart is left in, and the restart adds its own. This fix only deals with pads, synth and sampler. It was there before and is no worse now. Reported, not fixed.

### Should 2: the Stop part of the `a1.queued` test is fragile (the test, not the app)

The one failure in eight runs came from how the test measures, as far as I can tell. The test assumes Stop cuts everything within 18 ms of the press. I measured 193 cuts over 100 Stop presses: 15 of them were asked for 20 to 30 ms after the press, because the audio clock moves on by up to 12 ms while the Stop press is being handled. A hit due in that small gap gets flagged as "still sounding" although the fade has already silenced it (at worst a tick of about 2 ms at low level). I could not make the failure happen again in 300 more Stop presses (200 on the new build, 100 on the old), so this explanation is likely but not proven. The Stop code is identical on `main`. Suggest the test measures from the moment Stop actually ran.

### Could 1: a hit caught right at the tempo change may be shortened

On a device that handles audio in bigger blocks (phones often do), the app's clock reading can be a few milliseconds behind the true position. A hit that has only just begun could then be faded out over 10 ms instead of playing in full. It is a fade, so no click, and it happens only at the instant of a tempo change. I could not measure this in desktop Chrome; it comes from reading the code. No change needed in my view.

### Could 2: a cancelled hit can still choke its group

When a hit is queued, it books a cut for other pads in its choke group (for example a closed hat cutting an open hat). If that hit is then cancelled by a tempo change, the booked cut still happens, so a ringing sound in the same group can stop up to 70 ms before the restart. This already happened before the fix for hits after the restart point; the fix extends it to the 75 ms window. From reading the code, not measured. Very unlikely to be noticed.

### Housekeeping

- `LOG.md` (D15, Q3) and `REVIEWS.md` are up to date with the fix.
- `preview/index.html` is still an old copy (EXP 0.3.33 Looks). Not part of this fix; noted only.

## What I did NOT test

- No real devices: no iPhone, iPad, Android or Chromebook, and no Safari or Firefox. Desktop Chrome only.
- No listening. Everything above is measured from when sounds are asked to start and stop, not heard through speakers.
- No real MIDI keyboard or controller.
- Not the full 36-test suite (the builder ran it: 36/36, self-check). I ran the tests in the table plus my own probes.
- Swing, live recording during a tempo change, and choke groups during a tempo change were not probed.
- Could 1 and Could 2 are from reading the code, not from measurement.
- The live sites (Netlify, GitHub Pages) were not checked; this is the branch only.

## How the checks were run

- `python3 tests/run.py a1.queued` eight times, and `python3 tests/run.py smoke b9 a1.no_missed` once, with output sent to a scratch folder.
- My own probe script, kept outside the repo, run against both the old build (`main`) and the new one: pad 3 on every step, pad 1 on the beats, pad 6 off the beat, then 24 to 40 tempo or time-signature changes at random moments while playing; a second version with synth notes on every step; a third with the metronome on; a fourth pressing Stop 100 times.
- All checks here are "independent check". Model used: Claude Fable. No other agents were used.
