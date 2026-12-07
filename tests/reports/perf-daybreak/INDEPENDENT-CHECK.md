# Independent check: EXP 0.3.40 Lighter

- Branch: `perf-daybreak`
- Commit: `c8aea17`
- Checked by: Claude (Fable), independent check. I did not build this change.
- Date: 7 Dec 2026
- Compared against: `origin/main` (EXP 0.3.39 Bases)

## Verdict

**READY to push. No Must findings.**

One thing to know before you say "push": the full test suite on this commit shows 36 of 37, not 37 of 37. The one failure is the "Inside the echoes" picture test. I re-ran that test six times on each build: it failed 1 of 6 on the new build and 2 of 6 on the old (live) build. So it is an unreliable test, not something this change broke (see S1).

## Results

| | What was checked | Result | Evidence |
|---|---|---|---|
| A | The change is limited to the three approved items, their comments and the version labels | PASS | `index.html`: 3 code changes, 1 new style line for the two meters, 3 comments, and the version in 5 places (title, description, header, footer, in-app version). `sw.js`: comment and cache name. `tests/run.py`: version only. `LOG.md`: rows R10 and D24. Also on the branch but not in the app: two measuring scripts in `tests/tools/` (from R10). |
| B1 | Sequencer rows and mixer strips cannot miss a recolour | PASS | Read the code. Every rebuild of the sequencer empties and refills the grid itself, and every rebuild of the mixer adds new strips; both are still seen by the narrowed watcher. The colours depend only on what is inside those rows and strips, so changes elsewhere on the page never mattered. Slider fill code is untouched. |
| B2 | Meters: nothing else sets or reads the old bar width; the on-screen watcher starts properly | PASS | Only the meter loop touches the two bars. No test or other code reads their width. The watcher starts correctly when Daybreak is not the first tab opened, and on phone width. Two small points: C1, C2. |
| B3 | The slower phone redraw does not make the picture less accurate | PASS | Each reading holds about 170 ms of sound and the phone redraw gap is about 67 ms, so nothing is skipped. What is drawn is the same; it just moves in steps about twice as large (roughly 6 px instead of 3 px). |
| C | Browser check: colours | PASS | Desktop (1280 px) and phone (390 px). 16 rows and 22 strips correct at load, after loading the drum kit, after switching the sequencer to Synth, Sampler and back to Drums (twice), after tapping a step, and on the Mixer tab. Also correct within two screen frames of a rebuild. Old and new builds gave identical results. All 299 sliders keep their fill, including one added later. |
| C | Browser check: meters | PASS | Both meters move with live input on desktop and at 390 px; keep moving after visiting Mixer and returning; keep moving after scrolling away and back; and work when the app was first used on the Pads tab. No page errors. Average levels match the old build (Input about 37-43 px vs 32-39 px of a 494 px bar on desktop). |
| D | Busy time, simulated phone (390 px, processor slowed 4x), one run each | PASS | Delay off: 22.6% -> 10.9%. Delay on, picture off screen: 79.8% -> 31.3%. Delay on, picture on screen: 83.5% -> 29.8%. Picture redraws 29.9 -> 15.0 a second. This agrees with the builder's figures in D24. |

## Findings

### Must

None.

### Should

- **S1. The suite result is 36 of 37, and the echo-picture test is unreliable.** `a2.inside_the_echoes_shows_the_real_repeats` failed in the full run ("repeats do not fade: heights 45, 29, 29, 17"). Re-run alone six times per build: new build 5 pass, 1 fail; old build 4 pass, 2 fail (both builds failing on the "Hold" part). The test runs at desktop width, where the picture code is unchanged. The log should record 36 of 37 with this explanation rather than a clean pass, and the test should be made steadier in a later step.

### Could

- **C1. A hair-thin sliver can stay on a meter after the sound stops.** Because the bar is only redrawn when it changes by a quarter of a percent, it can stop just above zero. Seen once: the Input bar stayed 0.7 px wide on the phone after input was switched off. At most about 1 px on a phone or laptop. The old build always returned to zero.
- **C2. The on-screen watcher reads "any" of a batch of reports rather than the latest.** If the meters come on screen and go off again very quickly, the meters may keep working while hidden until the next change. Costs a little power in a rare case; nothing visible goes wrong.
- **C3. The meters are slightly livelier at the top.** Short peaks reach a little higher than before (Input peak about 91% vs 83% of the bar on desktop; more noticeable on the phone), because the old CSS smoothing cut short peaks. Averages are the same. Worth a look by eye on your iPhone.
- **C4. Noticed, not changed, same in the old build:** with input and delay both off, the Return meter can rest at about 3% instead of empty.
- **C5. The limiter light and the words under the picture also update 15 times a second on phones** (they share the picture's clock). A limiter flash shorter than about 1/15 of a second could be missed.

## What I did not do

- No real iPhone, iPad, Android phone or Safari. Everything ran in desktop Chrome made phone-like (headless, fake microphone that beeps once a second).
- No listening test. This change does not touch the sound path, and I did not check audio by ear.
- Did not re-run the full 37-test suite myself; I read its result and re-ran only the one failing test (six times per build).
- Busy time measured once per build (runs vary by about 5-10 points).
- Checked colours in the Garden Look only (the colours are set the same way in every Look).
- Did not test Looks, saving, loading or anything else outside the three changes.

## How it was checked

- Models and agents: one Claude (Fable) agent, working from a copy of the repo. No app or repo file was changed; this report is the only file added.
- Old build for comparison: a second copy with `index.html` and `sw.js` from `origin/main`.
- All checks here are independent checks. The suite run (36 of 37) was started by the builder.
