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
