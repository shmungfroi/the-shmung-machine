# EXP 0.3.41.1 Bar tidy: independent check

10 Dec 2026 · **INDEPENDENT CHECK** (not a self-check) · by one Claude Fable 5.2 agent (`claude-fable-5-2`) that built none of this batch. No other agents or models were used.

Checked: branch `input-bar-fixes` at `b6dab22`, against `main` at `fef64ca` (EXP 0.3.41 Bar). Spec: `reviews/spec-input-bar/framework-v2.md` (approved, LOG D7), plus the two follow-ups recorded in LOG R6 (Echo's Return meter markup; review docs pointed at Netlify). `framework-v1.md` (the original bar) was re-checked through the suite's i1 to i9 and my own runs.

The live sites could not be reached from here. Everything was run on the repo's own files, served locally with the Netlify headers, in Chrome for Testing 158 (headless). Nothing in the app was changed, committed or pushed. New files: this report, `check-tidy-shots/` (my screenshots), `check-tidy-run1/` and `check-tidy-run2/` (my two suite runs). My probe scripts were kept outside the repo.

## Verdict: READY WITH SHOULDS

The batch does what the approved spec asks, and every input control behaves exactly as on `main`. **No Musts. One Should, and it is paperwork, not the app** (the spec and log don't yet carry the two follow-up instructions as their own rows). Ten Coulds. Full suite 52 of 52, twice.

Two things are Justin's before "push", and neither is a defect: his preview of the screenshots (rule 6), and his answer to B7 ("then tap retry").

## Results, items 1 to 12

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | S1 Echo's idle line; F1 refusal once, in the bar only | **PASS** | Idle line reads "Start the delay when you want echoes. Input set-up is in the Input bar above." No mention of enabling, channel or monitoring. Refusal reason appears once on the page, in the bar, in all four paths: blocked microphone, the browser's own refusal (run with no test trick in the page), a loopback device, and no microphone support. Echo's line afterwards is never blank and never "Requesting…": it goes back to what it said before. "Input active: …" and "Input disconnected…" reach Echo's line word for word as on `main`. One edge case: Could 1. |
| 2 | S2 Guide lines | **PASS** | The four lines (Monitor, quick start, feedback fix, "Input won't connect") now say "in the Input bar". I read all 2,110 pieces of text on the page plus every tooltip and label: no line sends you to Echo or Echo's More for an input control. The only "Echo's More" lines are about Tone, LPF, Width and Ping-pong, which do live there. Compared with `main`, the page's text differs in exactly eight places, all intended (list below). |
| 3 | C5 refusal sentence | **PASS** | "The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry." No browser name, gives the next step. Same sentence when the browser itself refuses. The other two refusal sentences (loopback; no microphone support) name no browser and give a step. "then tap retry" is beyond the approved wording: B7, open, not failed. The Guide line and this sentence don't quite agree: Could 2. |
| 4 | C8 markup; both meters; no extra work | **PASS** | As Chrome reports them to assistive technology: a group named "Input set-up"; a meter named "Input level" and a meter named "Echo return level", each 0 to 100 with a value; the status pill is a polite status. Values move in steps of 10 with the sound (Input 0 to 80 seen; Return 0 to 30) and return to 0 on disconnect. The pill was not written at all during page load (watched from before the page started), nor when another control moved; it changed once on Enable input and once on disconnect. Meter work counted on `main` and on this build: identical. Off screen, on another tab and with the page hidden: 0 level readings, 0 picture updates, 0 value updates for both meters (table below), at 1366 px and at 390 px. No new timers, no new per-frame work. |
| 5 | C1, C2, C3 and bar text, ten Looks | **PASS** | 1366 px, all ten Looks. Resting track outline against the bar: 3.40 (Regal) to 3.95 (Studio), same closed, open, on, refused and connecting. Input trim label: 0.0 px from the other two labels in all ten. Monitor's box: same surface, edge, corner and height as the fields, off and on, by style and by pixel. Bar text: 572 measurements (ten Looks, five states, plus Garden at 390 px), none under 4.5:1; lowest 4.71:1 (Sky's field labels and help line). Garden at 390 px: track 3.71, text 6.25 or better. Layout of every bar control compared with `main` at 17 widths (320 to 1920 px), Full Machine and Focus: from 861 px up only Input trim's label, readout and knob moved; below 861 px nothing in the bar moved; nothing clipped, overlapping or scrolling sideways at any width. Display scales: Could 3. My visual judgement is below. |
| 6 | Return meter: no visual effect | **PASS** | Build just before part 3 against this build, full page and Echo panel, Garden and Swiss at 1366 px and Garden at 390 px, Full Machine and Focus, folds closed and open (12 cases): identical, except where two pictures of the *same* build also differ (the moving echo picture and tone curve). `main` against this build: with the Input bar and the two version labels set aside, the only pixels that differ are Echo's reworded idle line. Two side effects of the new words outside the bar, neither from the Return meter: Could 4. |
| 7 | Behaviour unchanged | **PASS** | The same 36-step sequence on `main` and this build, at 1366 px Full Machine, 1366 px Focus and 390 px: **3,608 audio-engine calls on each, identical at all 36 steps**, in all three set-ups. Screen state, lists, saved settings and project-file values identical at 24 steps; the other 12 differ only in the intended words (Echo's idle line, the refusal sentence, Echo's line no longer repeating a refusal) and the version saved in the project file. Show all controls opens both folds and the bar; Show essentials only closes the folds and leaves the bar open (B6); bar closed on a fresh load and after reload; Focus shows the bar. |
| 8 | Scope | **PASS** | App files changed: `index.html` (45 lines added, 20 removed) and `sw.js` (2 lines: label and cache name). Nothing else: fonts, icons, manifest, `netlify.toml`, `preview/`, `tools/`, CLAUDE.md, REVIEWS.md, USAGE.md untouched. Every changed line in `index.html` read: version label (5 places), the words (idle line, refusal, four Guide lines), markup (pill, two meters, drop-down), the bar's own style block (15 lines), and four small script changes that serve those. Nothing in audio, MIDI, Pads, Sequencer, Mixer, Effects or saves. Three notes for the record: Could 5. Docs changed: review docs, logs, tests, reports only. |
| 9 | Version and service worker | **PASS** | "EXP 0.3.41.1 Bar tidy" in the title, description, header, footer, saved project file, `sw.js` comment and cache name. The nine remaining "EXP 0.3.41 Bar" mentions are code comments recording history. Upgrade, with the Netlify headers: a browser with 0.3.41 installed showed 0.3.41.1 on the very next load; the new worker took over, the old cache was cleared and another app's cache was left alone; with the server stopped the app still opened as 0.3.41.1, fonts and bar working. |
| 10 | C9 and review docs | **PASS** | The three files name the repo `the-shmung-machine`, `https://the-shmung-machine.netlify.app/` as the live link and `https://shmungfroi.github.io/the-shmung-machine/` as the identical backup. The "old manual upload" lines are gone. No `the-shmungmachine` left in them (it remains only in old test evidence and the build report's own description, both history). The app has no address or repo name in it anywhere: start address `./`, everything relative. Leftovers in those files: Could 6. |
| 11 | Tests | **PASS** | Run 1: **52 of 52 PASS** (a2 passed). Run 2: see "Suite" below. The six new tests are real: i12 and i13 FAIL on the build before the visual fix (trim label 14.7 px low; track 1.24:1), i15 FAILS on the build before part 3 (no meter), i10, i11 and i14 FAIL on `main`. The two corrections are legitimate: the version label, and i8 now looks for "microphone" because the approved sentence no longer says "permission". Two small test notes: Could 7. |
| 12 | Anything new | **1 Should, 10 Coulds** | Below. |

## Visual quality (rule 7), honestly

It passes. I looked at all ten Looks closed, open, input on, refused and connecting at 1366 px, and Garden at 390 px.

- **The meter track** is now a fine hollow outline, one pixel, in each Look's own ink. With no sound it reads as an empty meter, not a divider. It is not heavy: the well inside is as dark as before, so the bar stays quiet and the coloured level still stands out when sound arrives. This was the weakest point of 0.3.41 and it is fixed.
- **Input trim** now starts on the same line as Input device and Input channel, with its "0 dB" level with the fields. The row reads as one row.
- **Monitor's box** is indistinguishable from the fields beside it in every Look, light and dark. Ticked, it shows a green tick and nothing else changes, which is right.
- Nothing else in the bar moved. It still looks restrained and made by hand.

Where it is weakest, none serious: Monitor's empty tick box is plain white in Storm, Reggae, Regal and Dark (the browser's own box, same as before, used all over the app); the knob sits a long way right of its "0 dB" on wide screens (as before).

Screenshots: `check-tidy-shots/SHEET-1366-closed|open|on|blocked|connecting.png` (ten Looks each), `<look>-1366-<state>.png`, `garden-390-<state>.png`, `SHEET-390-<state>.png`, `SCALES-track-enlarged.png` (the track at 100, 110, 125 and 150% in five Looks), `echo-*-main.png` and `echo-*-build.png` (Echo before and after). The per-Look shots at other display scales were measured and then deleted to keep the folder small.

## Findings

### Must

None.

### Should

1. **The spec and the log don't carry the two follow-up instructions as their own rows (rule 8, docs only).** Echo's Return meter and the Netlify change were built on Justin's later word. They appear inside result row R6 and in the framework's progress line, but: there is no decision row quoting him for either (every earlier instruction has one, D1 to D7); the framework's "What gets fixed" table and test plan stop at C9 and i14, so i15 and the Return meter are not in the approved spec; and F2 still reads "Echo stays untouched" with no note that its markup was later changed on his word. Anyone checking this batch against the spec alone would call the Return meter change out of scope. Fix: two decision rows with his exact words, one table row and i15 in the test plan. No app change. (`reviews/spec-input-bar/LOG.md`, `framework-v2.md` sections 2, 4, 5.)

### Could

1. **Echo's line can be left behind in one rare case.** If a student presses Start delay (or Test sound) while "Connecting…" is still waiting on the browser's microphone question, and then refuses, Echo's line goes back to "Start the delay when you want echoes…" although the delay is running. The pill and button beside it correctly say "Delay running" and "Stop delay". Cause: the line is restored to what it said before "Requesting…", whatever happened in between (`index.html` 9183 to 9184). On `main` the line showed the refusal instead. Seen in my run; not covered by i10.
2. **The Guide and the refusal sentence disagree by one step (B7).** Refusal: "…tap Refresh inputs, then tap retry." Guide, "Input won't connect": "…then tap Refresh inputs in the Input bar." and stops there (`index.html` 5977). If B7 is kept, add the retry step to the Guide; if B7 is dropped, they agree again but the student is left without the step that actually reopens the input.
3. **At 110% and 125% display scale the track outline softens, in the test browser.** Measured lowest edge: 100% 3.40 to 3.95; 150% and 200% the same; phone (double density) 3.71; **125%: 2.31 to 2.61; 110%: 1.81 to 2.22** (ten Looks each; text stayed 4.5:1 or better at every scale). At those two scales the one-pixel line is spread over two device pixels, so it is thicker and paler rather than crisp. Looking at it enlarged (`SCALES-track-enlarged.png`) it still reads clearly as a track in every Look I checked, and it is far better than 0.3.41 (1.2 to 2.1 at any scale). The approved test is at 100% and passes. I can't tell from here whether a real laptop set to 125% draws it the same way. Worth one glance on such a laptop.
4. **The longer version label nudges the top of the page in two places.** (a) On a phone in Daybreak Focus the title "SHMUNG MACHINE" now sits about 20 px left of centre, because the version line above it ("…EXP 0.3.41.1 BAR TIDY") is longer than the title and the title lines up with its left end (`check-tidy-shots/header-390-focus-main-above-build-below.png`). It fits at 320 px with nothing cut off. (b) At some tablet widths (761, 800 and 911 px of those I measured) the label wraps onto one more line in the top bar, which makes the top bar 12 px taller and moves the page down by that much. The label was already wrapping there on `main`. Both go away when the label is short again. Separately, and as intended: Echo's new idle line is shorter, so on narrow screens Echo is one line (18 px) shorter than on `main`.
5. **Scope, for the record (none is a defect).** (a) The step that draws each meter now also writes the screen-reader value. The drawing itself is unchanged and the write happens only when the picture changes; this is what C8 and part 3 asked for. (b) Monitor's box also gained a hand cursor and the fields' hover tone; C3 asked for the tone only. Both match how the fields behave. (c) The status pill's words are now written only when they change, which the live region needs.
6. **Leftovers in the three review docs.** `CHATGPT-PROJECT-INSTRUCTIONS.md` step 2 still says "If REVIEWS.md isn't on `main` yet, open it from the `reviews-setup` branch": it has been on `main` for a while and that branch is not on this machine's list. The two briefs still say "Item: EXP 0.3.33 Looks", "1.35 MB", "the search description still says EXP 0.3.13.1", and ask "GitHub Pages vs Netlify: which suits a student link best", now answered. Those two are the brief of a finished review, so this only matters if they are reused. The builders reported the brief items.
7. **Two test notes.** i14 says the pill is "not rewritten on load", but it starts watching after the page has loaded, so it proves "not rewritten when another control moves". My own watch from before the page loads confirms nothing is written on load. i10 doesn't cover Could 1.
8. **"This browser cannot open an audio input here. Use HTTPS or localhost."** is now the headline in the bar when a browser has no microphone support. It names no browser and gives a step, so it passes C5, but a student can't act on it, and the button beside it says "Permission blocked · retry" though nothing was blocked. Old wording, left for Justin's decision by the builders.
9. **Screen-reader fine print (markup only; no screen reader was used).** (a) While a meter is off screen its value freezes at the last level, as its picture does, so a reader asked for it there may hear an old number; it corrects on return and goes to 0 on disconnect. (b) On Enable input a reader will likely hear two messages that mean the same: the existing pop-up message "Shared input enabled" and the pill's "Input active". (c) Test sound's echoes are quiet, so the Return meter mostly reads 0 with the odd 10 (the builders reported this).
10. **Not from this batch, same on `main`:** with the delay running, the echo picture's own level readings carry on (about 86 a second) on another tab of the app and when I forced the page to report itself hidden. The two meters this batch touched do rest. A real hidden page stops all drawing anyway. Mentioned only because I was counting.

## Open decisions for Justin

1. **B7:** keep "then tap retry" in the refusal sentence? Recommended: keep it, and add the same step to the Guide's "Input won't connect" line (Could 2).
2. **Preview (rule 6):** `tests/reports/input-bar/shots-tidy/CONTACT-SHEET.png` and `BEFORE-AFTER.png` are the builders' sheets; mine are `check-tidy-shots/SHEET-1366-*.png`. Nothing visual goes live before you've seen it.
3. **The "Use HTTPS or localhost" message** (Could 8): reword for students, or leave?
4. **125% laptops** (Could 3): glance at the bar on one, before or after "push". If the line looks faint there, the fix is a slightly thicker outline.
5. Paste the updated `reviews/CHATGPT-PROJECT-INSTRUCTIONS.md` into ChatGPT's project (the repo copy doesn't change ChatGPT).

## Detail

### What differs in the page's words, `main` to this build (all intended)

1. Header and footer version label (2).
2. Echo's idle line.
3. Guide: Monitor line, quick start, feedback fix, "Input won't connect" (4).
4. New screen-reader name "Input set-up".

Plus, in messages that appear later: the refusal sentence. Nothing else.

### Meter work, counted over two seconds (delay running, fake microphone)

| situation | Input readings | Return readings | Input picture / value updates | Return picture / value updates |
|---|---|---|---|---|
| both on screen, `main` | 120 | 120 | 38 / none exists | 93 / none exists |
| both on screen, this build | 120 | 120 | 40 / 24 | 93 / 45 |
| bar scrolled off, Return on screen | 0 | 120 | 0 / 0 | 107 / 46 |
| both scrolled off screen | 0 | 0 | 0 / 0 | 0 / 0 |
| another tab (Pads) | 0 | 0 | 0 / 0 | 0 / 0 |
| page hidden | 0 | 0 | 0 / 0 | 0 / 0 |

Timers and animation-frame requests per second: the same on `main` and this build in every row. "Page hidden" was done by making the page report itself hidden, since a headless browser has no real background tab.

### Suite

- Run 1 (`check-tidy-run1/`): **52 of 52 PASS**, commit `b6dab22`. a2 (the known unreliable echo-picture test) passed.
- Run 2 (`check-tidy-run2/`): **52 of 52 PASS**, commit `b6dab22`. a2 passed.

## What I actually ran

- `python3 tests/run.py`, the full suite, twice (results above). Nothing else was running during the timing tests (b3, a1, b7, b8). In run 2 one of my layout probes ran alongside the later tests; everything still passed.
- The new tests against older builds: i12 and i13 on `b212270`, i15 on `2593164`, i8, i10, i11, i14 and b9 on `main`.
- My own probes:
  - a 36-step sequence on `main` and this build, three set-ups, recording screen state, saved values, the project file and every audio-engine call (this build was also run twice against itself to make sure the comparison is steady);
  - every piece of page text, tooltip and message, old against new;
  - four kinds of refusal including the browser's own, and three edge cases for Echo's line;
  - the accessibility tree as Chrome computes it, the status pill watched from before page load, and meter work counted in six situations on both builds;
  - screenshots and measurements of ten Looks in five states at 1366 px and Garden at 390 px; ten Looks closed and open at 110, 125, 150 and 200% display scale (including a 1366 px laptop set to 125% and to 150%);
  - the top bar on `main` and this build at 12 widths;
  - layout of every bar control, `main` against this build, at 17 widths from 320 to 1920 px, Full Machine and Focus;
  - pixel comparison of Echo and the whole Daybreak page across three builds;
  - the 0.3.41 to 0.3.41.1 service-worker upgrade and offline open;
  - a line-by-line read of the whole app diff, and searches for stale version labels, old repo names and absolute addresses.
- One correction to my own probes: my first contrast pass misread colours the browser reports in a newer format and included a label that is hidden on purpose. Fixed and re-run before any number above was recorded. My audio-call log also stamps each call with a clock offset that jitters by a hundredth of a second between runs of the same build; the comparison ignores that stamp and compares everything else.

## Not tested

- A real iPhone or any real phone or tablet (phone results are Chrome at 390 px, double density).
- Real microphones or audio interfaces; only Chrome's fake microphone.
- Safari and Firefox.
- Screen readers (VoiceOver, NVDA, TalkBack). Only the markup and what Chrome reports. How each reader speaks a meter or a polite status is not verified, and support for meters varies between readers.
- A real laptop at 125% display scale (Could 3).
- Listening. "Same sound" rests on the identical audio-engine calls.
- The live Netlify and GitHub Pages sites (not reachable from here; nothing is published).
- Hover looks beyond Monitor's box; power use.
