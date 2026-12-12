# EXP 0.3.41.1 Bar tidy — build report, part 1 (words, Guide, markup, tests, docs)

9 Dec 2026 · branch `input-bar-fixes` (from `main` fef64ca, EXP 0.3.41 Bar) · spec `reviews/spec-input-bar/framework-v2.md` (approved: "Go", F1-F5 as recommended)

Built by: one Opus 5.5 agent (`claude-opus-5-5`). No other agents or models used. Every check below is a **self-check** by the builder, not an independent check.
Part 2 (the visual finish C1 meter track, C2 trim label, C3 Monitor box, tests i12 and i13, all-Looks screenshots) is for a separate Fable agent and is **not** in this report. No visual styling was touched here.

## Results

| item | what was asked | result |
|---|---|---|
| S1 | Echo's line under the dials stops telling you to enable input, choose a channel or monitor | **PASS**. It now reads "Start the delay when you want echoes. Input set-up is in the Input bar above." |
| F1 | A microphone refusal shows once, in the Input bar only; "Input active" and "Input disconnected" messages still reach Echo's line | **PASS**. On a refusal Echo's line goes back to what it said just before "Requesting the selected audio input…" (on a fresh page, the idle line above), so it is never blank or stuck on "Requesting…". Covers all three refusal kinds: refused microphone (including the browser's own refusal, which goes through the same code), a loopback device, and a browser with no microphone support |
| S2 | Guide says Monitor and Refresh inputs are in the Input bar (the four lines named by the check) | **PASS**. Monitor line, quick start ("Monitor on (in the Input bar)"), feedback fix ("switch Monitor off in the Input bar") and "Input won't connect" ("tap Refresh inputs in the Input bar"). Rest of the Guide and every tooltip searched: no other line sends you to Echo for input. Every Guide line that names Monitor, Refresh inputs, Input device, Input channel or Input trim now says "Input bar" (6 lines) |
| C5 | Refusal sentence browser-neutral, with the next step | **PASS**. New text: "The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry." The old sentence was produced in one place only. **One addition to the approved wording, for your decision (B7 in the LOG):** "then tap retry". Refresh inputs only re-lists devices; it does not reopen the input, so without "retry" a student would be left waiting |
| C8 | Screen-reader markup, no visual change | **PASS**. Drop-down is a group named "Input set-up". "Input level" is now on a real meter (0 to 100) whose value follows the sound in steps of 10. Status pill is a polite live region; it is only rewritten when its words actually change, so nothing is announced on load or when other controls move |
| C9 | Old repo name in three review documents | **PASS**. `the-shmungmachine` → `the-shmung-machine` in `reviews/CHATGPT-PROJECT-INSTRUCTIONS.md` (5 lines), `reviews/spec-machine-review/PROMPT-FOR-CHATGPT.md` (2) and `REVIEW-BRIEF.md` (2). Every hit was the repo name inside a GitHub or GitHub Pages address. You'll need to paste the new instructions into ChatGPT's project yourself |
| F4 | Version EXP 0.3.41.1 Bar tidy everywhere | **PASS**. Page title, description, header, footer, the version saved in project files, the service worker label and its offline cache name (`shmung-EXP-0.3.41.1-Bar-tidy`). The manifest and the Guide don't print a version. Old code comments that say "EXP 0.3.41 Bar" were left: they record when each change was made |
| Rule | Every input control does exactly what it did | **PASS** (see "Before and after" below) |

## Tests

| test | result |
|---|---|
| i10 Echo's line, refusal in the bar only | PASS |
| i11 Guide says Input bar | PASS |
| i14 refusal wording and screen-reader markup | PASS |
| i12, i13 | not written here (part 2, Fable) |
| Full suite | see "Full suite" below |

**Corrections to existing tests (2):**
- `VERSION` in `tests/run.py` → "EXP 0.3.41.1 Bar tidy" (used by b9).
- i8 looked for the word "permission" in the refusal reason. The new sentence says "microphone" instead, so i8 now looks for "microphone". Nothing else in i8 changed.

## Before and after (self-check, not in the suite)

The same 20-step input sequence was run on `main` (0.3.41 Bar) and on this build, recording at each step: status pill, Enable input label, state and colour class, help line, Echo's line, the bar's problem line, bar open or closed, Monitor, device and channel lists and choices, trim, Start delay / Clear echoes, the delay pill, the toast, stored settings, the project file's Daybreak settings, and **every audio-engine call** (connect, disconnect, every level change, every microphone request with its settings).

Steps: load, Enable input, open bar, change device, channel 1, Monitor on, trim -6, Refresh inputs, Start delay, Test sound, Clear echoes, Stop delay, save project file, disconnect, refused, retry allowed, close bar, disconnect, no microphone support, reload.

**16 of 20 identical. 1,954 audio-engine calls on each, identical.** The 4 that differ differ only in words, exactly as intended:
- load and reload: Echo's idle line (S1);
- refused: Echo's line no longer repeats the reason; the bar's reason has the new wording (F1, C5);
- no microphone support: Echo's line no longer repeats the reason (F1).

(Device ids differ between the two servers because browsers give each site its own ids; they were matched by order before comparing.) The probe script was kept outside the repo.

## What changed

**index.html** (new line numbers)

| where | change |
|---|---|
| 268, 2457, 4731, 6004, 6013 | version label |
| 5456 | status pill: `role="status" aria-live="polite"` |
| 5457 | Input meter box: `role="meter"`, "Input level", 0 to 100, starts at 0 (was a plain box with the label) |
| 5462 | drop-down: `role="group" aria-label="Input set-up"` |
| 5534 | Echo's idle line |
| 5719, 5893, 5962, 5963 | Guide lines |
| 8906 | status pill written only when its words change |
| 9156-9159 | the idle line and refusal sentence, kept in one place each |
| 9166-9171 | refusal reason goes to the bar only; Echo's line restored |
| 9182 | refusal sentence used where the old "Chrome" one was |
| 9198, 9214-9216 | Input meter's screen-reader value, written only inside the meter's existing "only when it visibly changes" step, in steps of 10. No new timers or per-frame work; the meter still does nothing off screen or hidden (i6 and i14 pass). The meter's drawing itself is unchanged |

**sw.js** lines 1 and 5: label and cache name. **tests/run.py**: VERSION, i8 correction, i10, i11, i14. **Docs**: framework-v2.md status, LOG.md R4 and B7, this report, the three review documents (C9).

Not touched: audio, MIDI, Pads, Sequencer, Mixer, Effects, saves, any CSS, manifest, fonts, icons, `netlify.toml`, `preview/`, USAGE.md (the coordinator adds the row on publishing).

## Noticed, not fixed (reported only)

1. **The Guide's "Input won't connect" line** says to allow the microphone in site settings "then tap Refresh inputs in the Input bar". Like the old refusal, it doesn't say to tap Enable input (retry) after that. Not changed beyond adding "in the Input bar"; worth matching to the refusal sentence if you agree with B7.
2. **"This browser cannot open an audio input here. Use HTTPS or localhost."** (the no-microphone-support message) is technical for students. Browser-neutral already, so outside C5; now shown only in the bar.
3. **Echo's Return meter** keeps its "Echo return level" label on a plain box (same screen-reader gap C8 fixed for the Input meter). Echo was kept untouched (F2 spirit); a one-line fix if wanted.
4. **The review documents point ChatGPT at the GitHub Pages address** (now `shmungfroi.github.io/the-shmung-machine/`), which is the backup; the main student link is Netlify. Left as is.
5. **Old test evidence** (`tests/reports/batch-2a/check-evidence/probes.py`, `stopstress.py`) still contains the old repo name. Historical records; not changed.

## Not tested

- A real iPhone or any real phone or tablet.
- Real microphones or audio interfaces (only Chrome's fake microphone). The browser's own refusal was not re-staged; it uses the same code path as the in-page refusal that was tested.
- Safari and Firefox.
- A real screen reader (VoiceOver, NVDA). Only the markup was checked; how each reader speaks a meter or a polite status is not verified.
- Listening. "Same sound" rests on the identical audio-engine calls.
- The live sites. The visual side (part 2) and the independent check are still to come.

---

# EXP 0.3.41.1 Bar tidy — build report, part 2 (visual finish C1-C3, tests i12 and i13, screenshots)

9 Dec 2026 · branch `input-bar-fixes` · spec `reviews/spec-input-bar/framework-v2.md` (approved; F2: bar only, Echo untouched)

Built by: one Fable 5.2 agent (`claude-fable-5-2`). No other agents or models used. Every check below is a **self-check** by the builder, not an independent check. The independent check is still to come, by a fresh agent.

Styles only. No control, no wording (the refusal sentence and B7 are exactly as part 1 left them), no audio, MIDI, Pads, Sequencer, Mixer, Effects, saves or meter-drawing code was touched. Nothing is on `main`.

**For your preview (rule 6), look at these two first:**
- `tests/reports/input-bar/shots-tidy/CONTACT-SHEET.png`: all ten Looks, one tall image made for a phone (closed bar, then the open bar in two halves, then the phone).
- `tests/reports/input-bar/shots-tidy/BEFORE-AFTER.png`: the three fixes, before (the live app) and after, in Garden, Primary, Swiss and on the phone. All ten Looks are in `BEFORE-AFTER-C1-meter.png`, `-C2-trim.png` and `-C3-monitor.png`.

## Results

| item | what was asked | result |
|---|---|---|
| C1 | The resting Input meter track reads as a meter with no sound, in every Look, laptop and 390 px; at least 3:1 against the bar; from each Look's own colours; restrained | **PASS**. The track now has a fine outline in the Look's own ink, thinned until it stands 3:1 or better against the bar. Lowest 3.40:1 (Regal), highest 3.95:1 (Studio); phone 3.68:1. It was 1.2 to 2.1. Nothing else about the meter changed: same well, same size, same level colours |
| C1 | The moving meter looks unchanged or better and still does no work off screen or hidden | **PASS**. The level is the same 4 px bar drawn the same way, seen moving in all ten Looks. Scrolled off screen: 0 screen updates. On another tab: 0 level readings and 0 updates. Starts again on return. Laptop and phone |
| C2 | Input trim's label level with Input device and Input channel | **PASS**. 0.0 px apart in all ten Looks at 1366 px (was 14.7 px lower). Holds from 861 px to 1920 px, which is everywhere the four sit in one row. Its "0 dB" and knob now sit level with the fields |
| C2 | Phone drop-down fields not broken | **PASS**. At 860 px and narrower (two columns, then one on phones) every position is exactly what it was: 27 layouts compared with part 1 (9 widths from 320 to 860 px, three Looks), all identical |
| C3 | Monitor's box matches the fields in every Look and state; on stays distinct; text keeps 4.5:1 | **PASS**. Same surface, edge and corner as the fields in all ten Looks, by its styles and by the pixels on screen, off and on. On is still shown by the tick, as before. Monitor's words are 9.6:1 or better (7.7:1 or better under the mouse). See note 1 for "disabled" |
| Text | Bar text 4.5:1 or better in ten Looks and five states (closed, open, on, refused, connecting) | **PASS**. 572 measurements (Garden also at 390 px). Lowest **4.71:1** (Sky's field labels, the same as before this change). None under 4.5 |
| Rule | Every input control does exactly what it did | **PASS** (see "Before and after" below) |

### C1, Look by Look (resting track against the bar, 1366 px, measured from the pixels on screen)

| Look | before | after |
|---|---|---|
| Garden | 1.24 | 3.71 |
| Studio | 1.27 | 3.95 |
| Sky | 1.24 | 3.62 |
| Neon | 1.98 | 3.57 |
| Dark | 1.35 | 3.70 |
| Storm | 1.41 | 3.59 |
| Reggae | 1.28 | 3.49 |
| Primary | 2.09 | 3.90 |
| Swiss | 2.07 | 3.85 |
| Regal | 1.28 | 3.40 |
| Phone, 390 px (Garden) | 1.23 | 3.68 |

Also measured, not in the suite: the same numbers in Daybreak Focus in all ten Looks; phone widths 320, 360, 390, 414 and 760 px (3.67 to 3.71); and displays that draw at 150%, 175%, 200% and 300% (same as the table). See note 2 for 110% and 125%.

**What "3:1" is measured on:** the track's outline, which is what draws its shape. The well inside it is left as each Look had it (a shade off the bar), so the bar stays quiet and the level still stands out against it. If you would rather the whole track were a solid mid-tone, that is a heavier look; say so and I'll show it.

## Tests

| test | result |
|---|---|
| i12 trim label and Monitor box, ten Looks at 1366 px | PASS (and FAILS on the build before the fix, as it should) |
| i13 resting track 3:1, level still moves, no work off screen or hidden; ten Looks at 1366 px plus the phone | PASS (and FAILS on the build before the fix) |
| Full suite, run 1 (`tidy-run2`, commit 8eaa9c5) | **51 of 51 PASS** (a2 passed) |
| Full suite, run 2 (`tidy-run3`, commit e850b10) | **51 of 51 PASS** (a2 passed) |

Between the two runs only the test file changed (how i13 finds the track's edge, so it also measures correctly on doubled and tripled displays). The app files were the same in both.

## Before and after (self-check, not in the suite)

Part 1's probe had been kept outside the repo and was gone, so a short version was rebuilt. The same 20 steps (load, Enable input, open bar, change device, channel 1, Monitor on, trim -6, Refresh inputs, Start delay, Test sound, Clear echoes, Stop delay, save project file, disconnect, refused, retry allowed, close bar, disconnect, no microphone support, reload) were run on `main` (0.3.41 Bar) and on this build, recording the screen state, the saved settings and every audio-engine call.

**2,404 audio-engine calls on each, identical at all 20 steps.** 16 steps identical in everything. The 4 that differ differ only in part 1's intended words (Echo's idle line on load and reload; the refusal reason; Echo's line after "no microphone support"). Part 2 changed no words. (Part 1 counted 1,954 calls with its own probe; this one records more kinds of call, so the totals are not comparable, only the match is.)

Also: full-page pictures of part 1 and this build were compared with the bar open, in all ten Looks at 1366 px and Garden at 390 and 800 px. Every changed pixel is inside the Input bar. (In Studio two or three corner pixels of Echo's edge flickered once; the same flicker shows between two runs of the same build, so it is not from this change.)

## What changed

**index.html**, 15 lines of styles added, all inside the Input bar's own block (lines 4658 to 4718):

| where | change |
|---|---|
| 4658-4661 | the track outline colour, from each Look's ink (a touch stronger on Sky and Reggae, whose bars need it) |
| 4683-4686 | C1: the bar's meter track uses that outline |
| 4709-4711 | C3: Monitor's box takes the fields' surface, edge, corner and hover |
| 4715-4718 | C2: Input trim's label lines up, at 861 px and wider only |

**tests/run.py**: i12, i13 and their helpers. **tests/tools/input_bar_tidy_shots.py**: new, makes the screenshots and sheets. **tests/reports/input-bar/**: `shots-tidy/` (67 screenshots and 5 sheets), `tidy-run2/`, `tidy-run3/`. **Docs**: framework-v2.md progress line, LOG.md R5 and "Where to restart", this section.

Not touched: any script in the app, any wording, `sw.js`, manifest, fonts, icons, `netlify.toml`, `preview/`, USAGE.md, Echo and its Return meter.

## Screenshots (`tests/reports/input-bar/shots-tidy/`)

- Every Look at 1366 px: `<look>-1366-closed`, `-open`, `-state-on` (Enable input on), `-state-blocked` (refused), `-focus-closed`, `-focus-open`.
- Garden at 390 px (phones always wear Garden): `garden-390-closed`, `-open`, `-state-on`, `-state-blocked`.
- The level moving: `garden-1366-meter-moving`, `swiss-1366-meter-moving`, `garden-390-meter-moving`.
- `CONTACT-SHEET.png`, `BEFORE-AFTER.png`, and the three all-Looks before-and-after sheets.

## Noticed, not fixed (reported only)

1. **Monitor is never disabled by the app.** The brief listed a disabled state. No code switches Monitor off-limits, so there is nothing a student can see. i12 forces it in the test only, to show the box would still match the fields if it ever were.
2. **At 110% and 125% display scaling, in the test browser, every hairline in the app softens** across two pixels: field edges, buttons, the status pill, Echo's panel, and the new track line with them. The track is then drawn thicker and softer rather than crisp, and its lowest single pixel measures 1.8 to 2.6:1 instead of 3.4 or better. At 100%, 150%, 175%, 200% and 300% it is crisp and 3.4:1 or better. I could not confirm whether a real laptop set to 125% does the same (real Chrome usually draws these lines crisp); worth a glance on one if a student has it. Making the line immune would mean a thicker outline, which narrows the level on phones, so I left it.
3. **Monitor's tick box is white in Dark, Storm, Reggae and Regal** and dark in Garden and Studio. It was the same before; it is the browser's own tick box, used all over the app. Not touched.
4. **Echo's Return meter still has the old, faint resting track** (F2: bar only). Side by side the two meters now differ at rest. One line would match them if you want it.
5. **Between 761 and 860 px wide** (a small tablet, or a narrow window) Input trim sits beside Refresh inputs on a second row, so it has no label beside it to line up with. Unchanged from before; C2 was about the one-row layout.
6. Part 1's notes 1 to 5 above still stand.

## Not tested

- A real iPhone or any real phone or tablet (390 px is the test browser at phone size, drawn at double density).
- Real microphones or audio interfaces (only the test browser's fake microphone).
- Safari and Firefox. The outline uses a colour-mixing feature the rest of the bar already relies on, but it was only seen in Chrome 158.
- A real screen reader. Nothing in part 2 changes what one would read.
- Listening. "Same sound" rests on the identical audio-engine calls.
- A real laptop at 125% display scaling (note 2).
- The live sites. Nothing is published; this is all on `input-bar-fixes`.
- The independent check. Not run here by design.

---

# EXP 0.3.41.1 Bar tidy — build report, part 3 (Echo's Return meter markup, review docs to Netlify)

9 Dec 2026 · branch `input-bar-fixes` · Justin's instructions (9 Dec): "fix echo's return meter" (part 2's note 4 / part 1's note 3) and "point the review docs at netlify" (part 1's note 4)

Built by: one Opus 5.5 agent (`claude-opus-5-5`). No other agents or models used. Every check below is a **self-check** by the builder, not an independent check.

No control, wording, styling, audio, MIDI or meter-drawing code was touched. B7 ("then tap retry") and the "Use HTTPS or localhost" message are exactly as before (Justin's open decisions). Nothing is on `main`.

## Results

| item | what was asked | result |
|---|---|---|
| Return meter | "Echo return level" on a proper meter, the same way part 1 did the Input meter | **PASS**. The box that carries the label is now a meter (0 to 100, starts at 0). Its value follows the returning echoes in steps of 10 (0, 10, 20, 30 seen with the test browser's microphone through the running delay) |
| No extra work | Value written only at the existing "only when it visibly changes" point; no new timers or per-frame work; nothing off screen or hidden | **PASS**. The value is written inside the same step that already moves the meter's picture, and only when the rounded value changes (in 1.5 s: 64 picture updates, 22 value updates). Scrolled off screen: 0 updates. On another tab: 0 level readings, 0 updates. Starts again on return |
| No visual change | Pixel-identical Echo, Garden and Swiss at 1366, Garden at 390 | **PASS**. 30 pictures (Echo panel and full page; Garden, Swiss, Studio, Dark, Primary at 1366 and Garden at 390; Full Machine and Focus; at rest and after a test sound), each taken twice before and twice after, moving pictures masked. Every Garden, Swiss and 390 px picture is exactly identical. 29 of 30 match exactly; the 30th (Studio full page) differs only by Studio's known 3-14 corner pixels, which differ between two runs of the same build as well |
| Input meter unaffected | — | **PASS**. Same markup, same values, still moves with its own sound only; i13 and i14 pass |
| Review docs | Netlify the main/student link, GitHub Pages the identical backup, in exactly three files | **PASS**. `reviews/CHATGPT-PROJECT-INSTRUCTIONS.md` (line 13, plus one new backup line), `reviews/spec-machine-review/REVIEW-BRIEF.md` (lines 4-5), `reviews/spec-machine-review/PROMPT-FOR-CHATGPT.md` (lines 17-18). The false "old manual upload, EXP 0.3.13.1, not linked to the repo; review the GitHub link" lines are replaced by: live app Netlify (linked to the repo, every change to `main` goes live there), backup GitHub Pages (identical build, use it if the Netlify link won't open). **Justin must paste the updated instructions into ChatGPT's project himself**; the repo copy alone does not change ChatGPT |

## Tests

| test | result |
|---|---|
| i15 Echo's Return meter: role meter and name, value follows the echoes in steps of 10, never rewritten without a change, never more often than the picture, no work off screen or hidden, Input meter unaffected | PASS (and FAILS on the build before the fix, as it should). Uses a 1366 × 640 window so Echo can be scrolled right off the page |
| Full suite, run 4 (`tidy-run4`) | **52 of 52 PASS** (a2 passed). The run's header says "2593164 plus uncommitted app changes": it started a moment before the commit cd8a507, whose app files are exactly the ones tested |

## Before and after (self-check, not in the suite)

Part 1's 20-step probe was still on this machine and was rerun on `main` (0.3.41 Bar) and this build: **1,954 audio-engine calls on each, identical.** 16 steps identical in everything; the 4 that differ are part 1's intended words only (Echo's idle line on load and reload, the refusal reason, Echo's line after "no microphone support"). Part 3 changed no words.

## What changed

**index.html**, 3 lines: line 5517 the Return meter's box gets the meter role and range (its "Echo return level" name was already there); line 9212 the Return meter joins the Input meter in the existing on-change value write; line 9229 the comment says so. **tests/run.py**: i15 and its counters. **Review docs**: the three files above. **Docs**: LOG.md R6 and "Where to restart", framework-v2.md progress line, this section. Not touched: USAGE.md, CSS, any wording, `sw.js`, `preview/`, older logs and review replies.

## Noticed, not fixed (reported only)

1. **Test sound's echoes are quiet on the Return meter.** They peak at about 4-6% of its width, so in steps of 10 a screen reader mostly hears 0, now and then 10. Louder returns (a microphone through the delay) read 10 to 30. Same coarse steps as the Input meter, as asked.
2. **Both meters write their resting 0 once** when the meter loop first runs (the picture's scaleX(0) and the value 0). The Input meter did this already on `main`; harmless, not changed.
3. **The two review briefs still ask "GitHub Pages vs Netlify: which suits a free, universal student link best"** (REVIEW-BRIEF.md line 59, PROMPT-FOR-CHATGPT.md line 72). That is a question for the reviewer, not a pointer to the main link, so it was left. It is now answered in practice (Netlify); reword it if that brief is reused.
4. The briefs' "Item: EXP 0.3.33 Looks" and size "1.35 MB" are out of date (that review is already done). Not changed.
5. Parts 1 and 2's notes above still stand (B7 open; the HTTPS/localhost wording; 110%/125% hairlines; Echo's resting track still the old faint one, F2).

## Not tested

- A real screen reader (VoiceOver, NVDA): only the markup and values were checked.
- A real iPhone, real microphones, Safari and Firefox, listening.
- The live sites (not reachable from here; nothing is published).
- A second full-suite run for part 3, and the independent check (by a fresh agent, still to come).

---

# EXP 0.3.41.1 Bar tidy — build report, part 4 (Justin's D9: B7 Guide step, student HTTPS wording, stale Echo line)

Built 10 Dec 2026 on `input-bar-fixes` by one Opus 5.5 agent (`claude-opus-5-5`). No other agents or models used. Every check below is a **self-check** by the builder, not an independent check.

Justin, 10 Dec 2026, 08:08: "go with all recs and push. I've seen what i need to and we will come back to anyu other fixes later". Nothing else was changed: no control behaviour, styling, audio, MIDI, meter drawing, header or title row, and no wording other than the two lines below. Nothing is on `main`.

## Results

| item | what was asked | result |
|---|---|---|
| B7, Guide line | Keep "then tap retry" in the refusal sentence; make the Guide's "Input won't connect" line agree | **PASS**. Refusal sentence unchanged. Guide now: "Allow the microphone when the browser asks. If you said no, allow it again in the browser's site settings, tap **Refresh inputs** in the Input bar, then tap retry (**Enable input** again)." No other Guide or help line gives the shorter step |
| HTTPS message | Replace "This browser cannot open an audio input here. Use HTTPS or localhost." with the student wording | **PASS**. It was produced in one place only. Now "This page can't use the microphone here. Open the Shmung Machine from its https:// link in Safari or Chrome." Shown once, in the bar only (F1); the button still reads "Permission blocked · retry", the same as before; Echo's line goes back to what it said before. No test looked for the old text |
| Could 1, stale Echo line | Echo's line never left showing something false after Start delay or Test sound during "Connecting…" and then a refusal | **PASS**. Approach: when "Requesting…" is written, the app now also remembers that exact text. On a refusal, Echo's line goes back to its earlier line only if it still shows that "Requesting…" text, which means nothing else wrote to it in between. If Start delay, Test sound or anything else wrote a newer message, that message stays. One line of logic and one remembered value in `setInputButtonState` |

## Tests

| test | result |
|---|---|
| i10b (new): with the test kit's fake microphone held at "Connecting…", Start delay then refused, and Test sound then refused | PASS now; **FAILS on 313484c** (Echo's line went from "Delay running…" back to the idle line). Also checks: line never blank or "Requesting…", refusal once in the bar only, delay button still "Stop delay", and a plain refusal still restores the earlier line |
| i10, i11, i14 (unchanged) | PASS: plain refusals, the second kind of refusal (no microphone support, now the new wording), Guide lines, refusal wording |
| Full suite, run 5 (`tidy-run5`) | **53 of 53 PASS** (a2 passed). Header says "313484c plus uncommitted app changes": it started just before commit 10a3fde, whose app files are exactly the ones tested |

## Before and after (self-check, not in the suite)

The 26-step probe from the first check, extended to 36 steps (adds: disconnect, no microphone support, retry, disconnect, Enable input left waiting, Start delay while waiting, refused, Stop delay, retry, settings again), run at 1366 Focus, 1366 Full Machine and 390 Full Machine:

- **Against 313484c (part 3):** 3,477 audio-engine calls on each, identical. 34 of 36 steps identical in everything. The two that differ are the intended ones: step 23b the bar's message (new HTTPS wording) and step 23g Echo's line ("Delay running…" kept instead of the old "Input disconnected…"; this is Could 1 seen in the probe, an older line rather than the idle line).
- **Against `main` (0.3.41 Bar):** 3,477 audio-engine calls on each, identical. Only Echo's line differs (part 1's idle line and F1, and part 4's step 23g). Button states, saved settings and project file identical throughout.

## What changed

**index.html**, 5 lines: the remembered "Requesting…" text (line 9173), the refusal rule and its comment (9180-9188), the no-microphone-support message (9197), the Guide line (5977). **tests/run.py**: i10b and its helper. **Docs**: LOG.md D9, R8, B7 closed, "Where to restart"; framework-v2.md rows B7, C13, C14, i10b and the progress line; this section. Not touched: USAGE.md, `sw.js`, CSS, header, `preview/`.

## Noticed, not fixed (reported only)

1. **A second HTTPS line remains**, in the pad editor's recording hint: "Input recording requires HTTPS or localhost. The selected shared input is recorded dry." (`index.html` line 5103). Different sentence, not in this instruction; same student problem.
2. **The new message names Safari and Chrome.** C5 asked the refusal sentence to name no browser; i14 checks only the refusal sentence, so it still passes. This is Justin's approved wording, recorded so a later check doesn't flag it as a regression.
3. With no microphone support the button still says "Permission blocked · retry" though nothing was blocked (the check's Could 8, second half). Left as instructed ("button state/label still as before").

## Not tested

- A real page opened without https (simulated by removing the browser's microphone support), Safari and Firefox, a real iPhone, real microphones, screen readers, listening.
- The live sites (not reachable from here; nothing is published).
- A second full-suite run for part 4, and an independent check of part 4.

---

# EXP 0.3.41.1 Bar tidy — build report, part 5 (the top bar and the longer version label, the check's Could 4)

Built 10 and 13 Dec 2026 (interrupted in between) on `input-bar-fixes` by one Fable 5.2 agent (`claude-fable-5-2`). No other agents or models used. Every check below is a **self-check** by the builder, not an independent check.

Justin, 10 Dec 2026: "go with all recs and push ... we will come back to anyu other fixes later". This is recommendation 5. The label still reads "EXP 0.3.41.1 Bar tidy". Only header styling changed: no wording, behaviour, audio, MIDI, Input bar, meter or script. Nothing is on `main`.

## Results

| item | what was asked | result |
|---|---|---|
| (a) Phone, Daybreak Focus | Title back where `main` had it, within 1 px | **PASS**. Title centre against the middle of the screen: `main` -3.03 px, before -23.34 px, now -3.00 px. The same at every pixel width from 300 to 720 (the whole range where the top bar stacks), in phone landscape at 667 px, and with the computer layout forced at 390 px. The label sits centred over the title on one line, whole, on screen down to 300 px, no sideways scroll |
| (a) Phone, Full Machine | Same | **Nothing to do**: the title block is hidden there, on `main` too. Bar height 61 px (59 px at 720 to 760), same as `main` |
| (b) Top bar height, Daybreak Focus | Identical to `main` | **PASS**: 146.67 px (to 520), 100.67 (521 to 700), 104.67 (701 to 720), 75.34 (721 to 760), 47 (761 and up). Measured at every pixel width 300 to 1100 (phones wear Garden; from 761 px in Garden, Swiss Grid and Dark Arch) and at the 20 sweep widths up to 1920 in all ten Looks |
| (b) Top bar height, Full Machine, 966 px and wider | Identical to `main` | **PASS**: 52.67 px Garden, 47 px the other nine Looks. It was already identical before this fix |
| (b) Top bar height, Full Machine, 761 to 965 px (tablets) | Identical to `main` | **FAIL, not fixable by styling the label: OPEN as C15b.** See below |
| Label unchanged | Wording, readability, contrast | **PASS**. Same words, 9.5 px, weight 600, same spacing and colour as `main` in every Look measured, so the contrast is the same |
| Nothing clipped or overlapping | | **PASS** for this change: label clear of the title at every width tested. (Two overlaps that `main` already has are listed under "Noticed") |

### Heights at the widths asked for (px)

| width | Focus: main / before / after | Full Machine, Garden: main / before / after | Full Machine, other Looks: main / before / after |
|---|---|---|---|
| 320, 360, 390, 414, 480 | 146.67 / 146.67 / 146.67 | 61 / 61 / 61 | (phones wear Garden) |
| 600, 700 | 100.67 / 100.67 / 100.67 | 61 / 61 / 61 | |
| 760 | 75.34 / 75.34 / 75.34 | 59 / 59 / 59 | |
| **761** | 47 / 47 / 47 | **111.09 / 122.97 / 122.97** | 110.97 / 110.97 / 110.97 |
| **800** | 47 / 47 / 47 | **87.34 / 99.22 / 99.22** | **87.22 / 99.09 / 99.09** |
| 860 | 47 / 47 / 47 | 87.34 / 87.34 / 87.34 | 58.55 / 58.55 / 58.55 |
| **911** | 47 / 47 / 47 | **75.47 / 87.34 / 87.34** | 58.55 / 58.55 / 58.55 |
| 1024 to 1920 | 47 / 47 / 47 | 52.67 / 52.67 / 52.67 | 47 / 47 / 47 |

### Why the tablet band is not fixed (C15b)

Between 761 and 965 px in Full Machine the title sits in a narrow column beside the small transport and the four buttons, and the label wraps inside it. It wraps on `main` too: one to five lines depending on the width. The bar's height there is set by how many lines the label takes. The new label is 41 px longer, so at some widths it needs one more line than the old one did: at 86 of the 205 widths in Garden (761-763, 775-793, 796-818, 890-930) and 94 of 205 in the other nine Looks (769-779, 793-810, 813-836, 925-965). iPads 810, 820 and 834 px wide are among them; 768 and 1024 px are not.

To make the bar exactly `main`'s height at those widths the label would have to fit in the lines the old label used. It does not fit. So the only ways are to cut it, shrink it (to about 8 px, and even then not exact at every width), or change it, and each of those is a visible choice for Justin rather than a tidy-up. I built none of them. The choices:

1. Leave it: label whole, bar 12 px taller on some tablets.
2. A shorter label (for example "EXP 0.3.41.1 Tidy"). Both halves of Could 4 go away with a label no longer than the old one.
3. Cut the label with "…" at those widths. Keeps the height, loses "tidy" or part of it, and relies on a table of widths that would have to be redone at every version.
4. Tidy the tablet top bar as its own small job, later. This is the real fix: it would also deal with the two things under "Noticed".

Recommended: 1 now, 4 later.

## Tests

| test | result |
|---|---|
| i16 (new): top bar height against `main`'s stored heights, Full Machine and Focus, ten Looks, 20 widths 320 to 1920 px (238 bars); phone Focus title centre within 1 px of `main`'s; label whole, one line, centred, on screen, clear of the title | PASS now. **FAILS on 0313a42** ("the title's centre is -23.3 px from the centre of the screen; on main it is -3.0"). The stored heights pass on `main` itself in all ten Looks with nothing open. On this build 12 of the 238 bars are in C15b's band and one label line taller; the test allows exactly that there and nothing else, and says so in its result line |
| Full suite, run 6 (`tidy-run6`) | **54 of 54 PASS** on f147cb6 (a2 passed) |

Note on i16: its heights are `main`'s as measured for EXP 0.3.41 Bar. A later, deliberate change to the top bar or a longer label will trip it, which is its purpose; the stored heights then need re-measuring.

## Before and after (self-check, not in the suite)

- Every pixel width, Daybreak Focus 300 to 765 (`main`, before, after) and 761 to 1100 (`main`, after; Garden, Swiss Grid, Dark Arch): height identical to `main` throughout, title within 0.03 px of `main`.
- Every pixel width, Full Machine 761 to 1040, all ten Looks, `main` against the build before: the table of differing widths above. This fix does not apply above 720 px, so before and after are the same there (confirmed at the 20 sweep widths in all ten Looks by i16).
- The 36-step input probe from part 4: against 0313a42, 36 of 36 steps identical in everything at 1366 Focus, 1366 Full Machine and 390 Full Machine, 3,477 audio-engine calls on each. Against `main`, the calls are identical and 29 of 36 steps identical; the 7 that differ are the intended words of parts 1 and 4.

## What changed

**index.html**, 7 lines of header styling after line 3259 (one comment, one rule for the label, one for the title, inside "720 px and narrower, Daybreak Focus"). `git diff 0313a42..HEAD -- index.html` shows those 7 added lines and nothing else. **tests/run.py**: i16 and its stored heights. **Docs**: LOG.md R9, C15b in the open questions, "Where to restart"; framework-v2.md rows C15, C15b, i16 and the progress line; this section. Not touched: USAGE.md, `sw.js`, scripts, wording, `preview/`.

How it works, in one line: the label no longer counts towards the width of the title block, so a longer label cannot move the title; it simply sits centred above it. The 6 px in the rule holds the title at `main`'s exact spot.

## Screenshots (`tests/reports/input-bar/shots-header/`)

- **BEFORE-AFTER-HEADER.png**: one sheet for a phone: phone Focus (main, before, after, with the middle of the screen marked), tablet 800 px in Garden, Swiss Grid and Dark Arch (main against before-and-after), laptop 1366 px in the same three Looks.
- 21 single pictures: `phone-390-focus-garden-{main,before,after}.png`, `tablet-800-full-{garden,swiss,dark}-{main,before,after}.png`, `laptop-1366-full-{garden,swiss,dark}-{main,before,after}.png`. Phones always wear Garden, so there is one phone set.

## Noticed, not fixed (reported only)

1. **On `main` too, tablet Full Machine in Garden, 761 to about 830 px:** the title's first line ("SHMUNG") runs under the Play button of the small transport, and the version label stacks up to five lines in a column about 70 px wide. Visible in the tablet pictures. Not caused by this batch.
2. **The phone title is 3 px left of the middle on `main`** (about 6 px by eye, because the title's letter spacing trails on the right). I put it back exactly there, as asked, rather than centring it. True centre is a one-number change if Justin wants it.
3. In phone landscape at 667 px the title sits 34 px right of the middle, on `main` and now. Left as it is.

## Not tested

- A real iPhone or iPad, Safari and Firefox, display scaling (110%, 125%), a window with a classic scrollbar.
- The live sites (not reachable from here; nothing is published).
- A second full-suite run for part 5, and an independent check of parts 4 and 5.

