# Batch 2a — independent check

- **Checked:** branch `batch-2` at commit `37148a8` (EXP 0.3.35 Daybreak), against `BATCH-2A-SPEC.md` (A1–A7 and E).
- **Date:** 6 Dec 2026.
- **Who:** one Claude agent (Fable 5.2) that built none of this batch. This is the **independent check**. Nothing in the app was changed; only this report, six screenshots and my evidence files were added.
- **How:** the builder's test suite, plus my own probes in headless Chrome (Playwright), plus reading the change line by line against the live version (`main`).

## Verdict

**Ready for Justin's preview.** Every spec item passes, every regression check passes, and I found no Must-fix. There are six small Should items (two wording slips, two display weaknesses, two over-strict tests, one decision for Justin) that can be fixed before or after he looks.

## 1. The test suite

**36 of 36 pass** on `37148a8`. One honest note: my first full run was cut off by a session interruption after test 26 (all 26 passed); I ran the remaining 10 straight afterwards on the same commit (all 10 passed). So every test passed once, but not in one unbroken run.

### The two "sometimes fails" timing tests

I ran each five times.

| test | my 5 runs | did the app ever miss or delay a hit? |
|---|---|---|
| `b3.timing_autosave_never_late_or_dropped` | 4 pass, 1 fail | **No.** All 30 timed plays (about 9,700 hits): 0 missed, 0 late. |
| `a1.queued_hits_stop_choke_and_tempo_change` | 5 pass, 0 fail | **No** (see below). |

**Both are the test's measuring, not the app.**

- **b3 timing.** My one failure said "no full save after stop". In that run all 323 of 323 hits played on time. The test assumes there is always something new to save at the moment you press Stop. In that run a save had finished about a tenth of a second before Stop, so there was nothing left to save and the app correctly did nothing. The builder's earlier failure ("a long task contained a save") is the same kind of thing: at 4× slowdown a slow screen redraw happened to overlap a 3 ms save step. Again no hit was missed or late.
- **a1 queued hits.** It never failed for me in the test itself, so I pressed Stop 60 more times at random moments to catch it. 6 of 115 queued hits were flagged, and every one was a hit due **6 to 17 thousandths of a second after Stop was pressed**. Stop fades everything out over 10 ms and cuts it at 18 ms. So those hits either start already silent or give at most a 4 ms faded tick at the instant you press Stop. The test counts that as "still sounding"; an ear would not. No hit due later than 18 ms after Stop ever sounded.

Both tests should be loosened so they stop crying wolf (Should 5 below).

## 2. Spec items

| item | result | evidence (my own probes unless marked) |
|---|---|---|
| **A1** no missed or late hits, normal and 4× slow | **PASS** | My own harder run: Daybreak on screen at Character 60 (two-lane picture, fragments playing), both More folds open, Test sound every 1.5 s so the picture never rests, autosave every 2 s, 128 BPM. 2 runs at normal speed and 3 at 4× slowdown, 30 s each: **1,294 of 1,294 hits, 0 missed, 0 late, 0 doubled**. Screen still drew 57–60 frames a second. Builder's test: 0/0 over 6 more runs. |
| **A2** picture shows the real echoes | **PASS** | Time 369 ms → repeats drawn 0.370–0.378 s apart; 907 ms → 0.910–0.916 s apart. Feedback 10% → 1 repeat visible; 50% → 5, shrinking; 90% → 6, barely shrinking. **Echo level at 0 → the repeats vanish from the picture, only the original sound is drawn** (so it is the real return, not a drawing of what should happen). Hold → 12 even-height repeats and the words "Holding". Character 0 → one lane, fragment key hidden; Character 60 → second lane appears; back to 0 → gone again. Picture is 124 px drawn into a 124 px box (not squashed), laptop and phone. Nothing drawn while on another tab. With "reduce motion" on it redraws about twice a second. |
| **A3** essentials first, More folds | **PASS** | Fresh browser, laptop and phone: the only controls showing are Enable input, Monitor, Start delay, Clear echoes, Test sound, Time (sync/free + note length), Feedback, Hold, Echo level, Character, Tempo, time signature, the two More bars and the three buttons at the top. Both folds start closed. Compared with the live version: **every one of its 675 ids still exists except `daybreakReleaseLocks`** (the "Return N to Character" button, retired on purpose by A5). With both folds open every old control is visible; the two that only appear in a mode (Free time slider, Auto Filter free rate) appear when that mode is chosen. Fold state survives a reload (both open → both open; close Echo's → Echo closed, Transform open). |
| **A4** Auto Filter is one unit | **PASS** | Switch, Type, Motion, Depth, Centre, Rate, Resonance, Position, Direction and the movement track all sit inside one box in Echo's More; no Auto Filter control is anywhere else. Builder's test confirms the same at 390 px. See screenshot 2. |
| **A5** Character offsets instead of locks | **PASS** | Tweaked 3 controls at Character 20 (Scatter +15, Fragment size −200 ms, Pitch +5), moved to 80: all 12 settings that differ between 20 and 80 moved (the 13th, the fragment layer switch, moves between 0 and 80), the three tweaks rode along (Scatter 78→92, Size 320→120, Pitch 18→23), the other ten matched an untweaked machine exactly. Reset tweaks → identical to untweaked; Undo brought the tweaks back. **Old project:** I made one in the real live version (0.3.34) with 5 locked controls, opened it here: all 13 values identical. Moving Character afterwards moved everything, tweaks kept; re-saving writes offsets, no locks. |
| **A6** Repeatable switch | **PASS** | On: two starts gave identical fragments (timing, length, pitch, stutter); a third start after switching off and on again matched too. Off: every run different. I compared only 6 events per pair (Character 55 makes few fragments in 7 s); the builder's test compares 18. Saved in the project file (builder's test). |
| **A7** honest Character words | **PASS** | I read all six stage descriptions: each talks only about fragments; none mentions darker, saturated or coloured echoes. One nearby sentence is loose (Should 2). |
| **E** two machines on the page | **PASS** | Echo panel holds 37 controls (input, Start, picture, Time, Feedback, Echo level, tone, Hold, Auto Filter, Return, input set-up). Transform panel holds Character plus 20 fine controls, Reset tweaks and Repeatable. None in the wrong panel. |

## 3. Regressions

| check | result | evidence |
|---|---|---|
| No browser pop-ups added | **PASS** | No `alert`/`confirm`/`prompt` in the added lines; none appeared in any of my probes or the suite. (The browser's own "leave page?" question on reload with unsaved work is batch 1 behaviour and is unchanged.) |
| Nothing new on the pad note-on path | **PASS** | One changed line in `playPad`: a pad in a choke group now compares one time value to decide "cut now" (a live hit, as before) or "cut when the queued hit sounds". No new work for a live hit. |
| Unsaved-work confirm | **PASS** | suite `b2` (in-page box, Cancel keeps work). |
| Save-failure message | **PASS** | suite `b4`. |
| Two tabs keep 16/16 sounds | **PASS** | suite `fix.two_tabs_keep_sounds`. |
| Version string everywhere | **PASS** | Title, header, footer, description, project file, service worker cache all read "EXP 0.3.35 Daybreak" (my runtime read + suite `b9`). Older numbers appear only in code comments. |
| No network calls added | **PASS** | Recorded every request in a full Daybreak session: 19, all to the app's own files (page, 3 fonts, icons, manifest, service worker). None external. |
| `preview/` unchanged vs main | **PASS** | `git diff origin/main -- preview` is empty. App files changed vs main: `index.html`, `sw.js` only. |
| No console errors | **PASS** | None in any probe. |

## 4. Design

Screenshots are in `check-shots/` (1–4 at 1280 px: Garden closed, Garden all controls open, Storm, Primary; 5–6 Garden at 390 px, Character 0 and 60).

**It looks designed, not generated.** The page has a clear order (two named panels, one big action, a picture, three large numbers, a quiet More bar), it uses each Look's own colours and type (Poiret panel names in Garden, plain grotesque in Storm and Primary), and nothing is decorated for its own sake. It does not have the template tells: no gradient cards, no icon-plus-heading grids, no rounded pill rows. In Primary it reads like a different instrument in the same family, which is what a Look should do.

Specific places that are weaker:

1. **Fragments are hard to see in dark Looks.** In Garden and Storm the fragment shapes are dim blue/orange smears on near-black (shot 1, shot 3). In Primary they read well (shot 4).
2. **Phone Character scale.** Only "Dawn" and "Collapse" are labelled; the three middle stages are empty tick marks (shots 5, 6).
3. **Fine controls grid is a little ragged** (shot 2): the tick-boxes "Lock fragments to tempo" and "Allow reverse fragments" sit in boxed cells among bare sliders, and "Extreme behaviours — Fine control beneath Character" keeps an older heading style.
4. **Auto Filter when Off** is dimmed so far that its labels are hard to read on a laptop (shot 2). Dimming is right; this is slightly too much.
5. **Character is below the first screen on a laptop** (it starts about 950 px down at 1280×800). It is "beneath", as the spec says, but a first-timer has to scroll to find it.

## 5. The builder's three open items

| item | is it a problem? |
|---|---|
| Daybreak labels are sentence case; other tabs use bold small capitals | **Not a defect, but visible.** Switching from Daybreak to Effects you can see two label styles. Daybreak's is the calmer and better one. The spec said Daybreak only, so this is expected. Justin's call: accept for now and bring the other tabs across in a later batch, or put the capitals back. |
| "Explore sound design" renamed "Show all controls" / "Show essentials only" | **No.** It says exactly what the button does. No leftover of the old name on screen. |
| Guide's Daybreak section reworded | **Mostly fine, two slips** (Should 1 and 2 below). The new wording matches the new layout and names. |

## 6. What to do

**Must:** none.

**Should**

1. Guide → Troubleshooting → Squealing feedback still says "lower **Repeats**". The control is now called **Feedback**.
2. Transform's subtitle and the Guide say "Character cuts **the echoes** into fragments". By default fragments are cut from the incoming sound ("Capture from: Input only"), and the phrase can be read as Character changing the echoes, which A7 set out to stop saying. "Cuts your sound into fragments" would be accurate.
3. Make fragment shapes brighter in dark Looks.
4. Phone: label the middle Character stages, or drop the empty ticks.
5. Loosen two tests so they stop failing on non-problems: `a1.queued…` should ignore hits due within 20 ms of Stop; `b3.timing…` should not require a save after Stop when nothing changed, and should not count a slow redraw that merely overlaps a save step.
6. Justin to decide the sentence-case question above.

**Could**

- The Effects tab is headed "06 · Transform"; Daybreak now has a panel called Transform. Two different things with one name.
- Tidy the fine-controls grid; ease the Auto Filter Off dimming; consider getting Character onto the first laptop screen.
- From reading the code only (not seen happening, and it is batch 1 code, unchanged here): if a save is mid-flight 0.4 s after Stop, the save-on-stop is skipped and the work waits for the next 30-second autosave.
- Builder's stated trade-offs, confirmed in the code: step and mute edits can take 0.2 s (up to 0.5 s on a struggling machine) to be heard, and choke groups now cut exactly on the beat instead of slightly early.

## 7. What I could not test

- A real phone, a real slow laptop, Safari, Firefox. Everything was headless Chrome with simulated 4× slowdown and a simulated 390 px screen.
- A real microphone. The picture was tested with the Test sound; timing with Chrome's fake input.
- Listening. All sound checks are measurements of what the app asked the audio engine to do, not what a person hears.
- Screen readers and keyboard-only use.
- Looks other than Garden, Storm and Primary.
- One unbroken 36-test run (see section 1).

## Evidence files

- `check-shots/` — six screenshots.
- `check-evidence/probes.py`, `stopstress.py` — my probe scripts; `probe-*.json` — their raw results.
- `check-evidence/full-run-first-26.log`, `b3-timing-runs-2-to-5.log` — suite output.

---

# Re-check after Should fixes

**Date:** 6 Dec 2026 · **Checked:** branch `batch-2` at `b9f708b` (the fixes are commit `8956a57`) · **Kind of check:** independent check, by a Fable agent that built none of this and none of the fixes. I did not change the app or the tests.

## Verdict

**Ready for Justin's preview.** All six fixes from D13 are done, nothing else in the app changed, and the full suite passed 36 of 36 in one unbroken run. One test (`a2`) is known to fail now and then; I could not make it fail, and my reading is that the test is fragile, not the app (details below). Nothing here is a Must.

## The six fixes

| # | Fix | Result | What I saw |
|---|---|---|---|
| 1 | Guide no longer says "lower Repeats" | **PASS** | Troubleshooting → Squealing feedback now reads "lower **Feedback** or **Echo level**". No control is called Repeats anywhere in the app; the word only appears as ordinary English ("how many times the sound repeats"). |
| 2 | Character wording is about the fragments only | **PASS** | Transform's subtitle and the Guide both say "Character cuts **your sound** into fragments and plays them back". The Guide adds "It changes the fragments only; the echoes stay as the Echo panel makes them." The phrase "cuts the echoes" is gone. |
| 3 | Fragments clearly visible in dark Looks | **PASS** | Measured how strongly the fragment shapes stand out from the dark picture (1 = invisible, 3 = clearly readable). Garden: typical shape went from 1.06 before the fix to 3.5 now. Storm: from 1.2 to about 2.1, brightest shapes above 5 in both. In my Garden screenshot the blue, violet and orange shapes are plain to see. Light Looks are untouched (the brighter drawing only switches on when the picture's background is dark). Note: older, fading fragments in Storm are still the quietest thing on the page, by design. |
| 4 | Phone Character scale shows the middle stage names | **PASS** | At 390 px all five names are shown and readable: Dawn, Daybreak, Fracture, Rupture on one row, Collapse tucked one row down at the right end (its stretch of the slider is too short for the word). Nothing overlaps, nothing runs off the screen, and the current stage is highlighted. Same result at 360 px. |
| 5 | The two timing tests loosened without weakening them | **PASS** | See below. |
| 6 | Daybreak labels back to the app's old label style | **PASS** | I compared every Daybreak label with the app as it was before batch 2a, and with the other tabs. 40 of 44 labels are now identical to the old app (small capitals, same size and spacing as Pads, Synth, Sequencer, Effects). The other four (Time, Feedback, Echo level, Character) are small capitals too, just a little larger (13 px, not 10.5) because they head the big controls. No text anywhere on Daybreak changed case compared with the old app. No label on any other tab changed. |

## Fix 5 in detail: are the two tests still doing their job?

**Yes.** In both, the part that catches a real problem is still there; only the false alarm was removed.

- **Stop test (`a1.queued…`)**. Before: any hit due after Stop that started at all was a failure. Now: a hit due in the first 20 thousandths of a second after Stop is allowed to start, because the app is already fading everything out at that moment (I confirmed in the code that Stop fades over 10 ms and cuts at 18 ms). But a new check was added: those hits **must still be cut off with the fade**, or the test fails. Any hit due later than 20 ms after Stop must not sound at all, as before. The test still insists on seeing at least 3 queued hits, so it cannot pass by measuring nothing. This run: 7 queued hits, all silenced.
- **Save test (`b3.timing…`)**. Before: it demanded one more save after Stop even when nothing had changed. Now: the test makes a real change just before Stop (it switches on one step) and then checks that the newest saved copy **contains that change**. If the save did not happen, the test fails. That is a stricter check of the thing that matters.
- Same test, slow-screen part. Before: any slow moment that happened to overlap a save was blamed on saving. Now: saving is blamed only if the save work itself took 25 ms or more of that slow moment, and a new check fails the test if any single save step takes 50 ms or more.
- **Unchanged and still enforced:** at normal speed, zero missed and zero late hits; at any speed, zero missed or late hits near a save; at least three saves must happen while playing; no sound data written while playing.
- One honest limit: in this test a save happens every 2 seconds, so the regular timer could rescue a broken "save on Stop". That is covered by a separate test (`b1.live_hits…space_stop_saves`), which switches the timer off so that only Stop can save. It passed.

## Full suite

One unbroken run of all 36 tests at `b9f708b`: **36 of 36 passed** (about 16 minutes). Both timing tests passed: 0 missed and 0 late at normal speed and at 4× slowdown.

## Did anything else change?

**No.** I read every line the fix round changed in the app (39 lines in `index.html`). All of it belongs to the six fixes: two wording changes, the Guide word, the fragment brightness, the phone scale and the label style. The version label, the offline file and the preview copy were not touched. The test file changed only in the two timing tests and their results table.

## Test `a2` (echo picture heights): is the app wrong sometimes, or the test?

**My judgement: the test's measurement is fragile. The echo picture is not misbehaving in a way a student would see.**

What I did:
- Ran `a2` alone 6 times: **6 of 6 passed**. It also passed in the full run.
- Sent the identical test sound through the delay 72 more times (at normal speed and at 4× and 6× slowdown) and read the bump heights each time. The order was **never wrong**: the sound itself was always the tallest, and each echo was shorter than the one before.
- So I could not reproduce the failure. The builder saw it 2 times in 8.

What I found:
- Even with exactly the same sound every time, the measured height of a bump wobbles. The first bump read anywhere from 43 to 49, the third from 21 to 29. So the test is comparing numbers that carry a few pixels of noise.
- In the builder's failed run the three echoes were their normal height (37, 27, 17) and only the original sound read low (35, normally about 47). The echoes were drawn correctly; one bump was drawn about 6 pixels short.
- Likely cause (from reading the code, not proven): the picture listens once per screen frame, and the Test sound is a very short click whose loudest moment lasts only a few thousandths of a second. If a frame lands badly, or the screen stalls for a moment, the picture catches the click just after its loudest point and draws it a little short. A voice or an instrument lasts far longer than that, so this would not show in real use.
- The positions of the bumps (which is what shows Time) were right every time.

What the test should measure instead (not changed, for a later round):
- Not "bump 1 is taller than bump 2 is taller than bump 3" on a single click. Instead, the **overall fade**: for example, that the third echo is clearly shorter than the first (by a set margin), with a few pixels of tolerance between neighbours, or the average over three or four test sounds.
- It should keep checking what it already checks well: that the bumps appear, that they are one Time apart, that Feedback changes how fast they fade, and that Hold keeps them level.

Could (for the app, later, not a fault): have the picture read all the sound since the last frame, so that even a very short click is always drawn at full height.

## What I used and what I did not run

- Independent check by one Fable agent. Headless Chrome only (`/usr/bin/google-chrome`).
- Run: the full suite once; `a2` alone 6 times; my own measurements of labels (old app, before the fixes, now), the phone scale at 390 and 360 px, fragment visibility before and after the fixes in Garden and Storm, and 72 bump-height readings.
- Looked at 2 screenshots (phone Character scale at 390 px; Daybreak at 1280 px in Garden with fragments playing). They are not saved in the repo; the builder's `fix-shots/` show the same things.
- Not run: a real phone, Safari, Firefox, a real microphone, listening by ear, Looks other than Garden and Storm for the fragment check, and no deliberate break-the-app trial to prove each loosened test still fails (that part is from reading the tests).
