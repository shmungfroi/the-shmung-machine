# EXP 0.3.41 Bar: independent check

9 Dec 2026 · **INDEPENDENT CHECK** (not a self-check) · checked by one Claude Fable 5.2 agent (`claude-fable-5-2`) that did not build the bar. No other agents or models were used.

Checked: `main` at `fef64ca`. Its app files are the same as the 0.3.41 Bar push (`b3a9519`); the later commits are documents only (confirmed with a file comparison). Compared against EXP 0.3.40 Lighter (`e8564fe`). The spec is `reviews/spec-input-bar/framework-v1.md`.

The live sites could not be reached from here, so everything was run on the repo's own `index.html`, served locally in Chrome 158 (headless). Nothing in the app was changed, committed or pushed. The only new files are this report, `check-shots/` (my screenshots) and `check-run1/`, `check-run2/` (my two suite runs).

## Verdict: READY WITH SHOULDS

The bar does what the approved spec says, on laptop and phone widths, in Full Machine and Daybreak Focus, in all ten Looks. Every input control behaves exactly as it did in 0.3.40. **No Musts.** Two Shoulds, both wording: Echo's status line, and the Guide not saying where Monitor now lives.

## Results, items 1 to 11

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | The eight controls exist once each, inside the bar, by their original ids; none left in Echo | **PASS** | Each of Enable input, Monitor, Input meter, Input device, Input channel, Refresh inputs, Input trim and the status pill found exactly once, inside the bar, not in Echo, More, the header, the action row or the meter bank. No id from 0.3.40 is missing; the only new ids are the bar's five. No duplicate ids in the page. Return level is still in Echo's More; Return meter still in Echo. Action row is Start delay, Clear echoes, Test sound; the three fill the row with nothing clipped at 12 widths (320 to 1920 px), Focus and Full. |
| 2 | Position, size, opens down, closed on load, remembered in the visit, Focus, closed contents | **PASS** | Directly under the title row and above Echo, same width as Echo and the Daybreak page at 320, 390, 760, 861, 1024, 1366 and 1920 px, Focus and Full (1366: 1318 px; 390: 372 px). Opening pushes Echo down by exactly the drop-down's height (124 px laptop, 408 px phone) and it returns on close; no control on the page is covered. Closed on a fresh load and in a new browser tab even with both More folds remembered open. Stays as left across tabs and Focus/Full; nothing is stored. Closed it shows only the title, status, meter and Enable input. |
| 3 | Behaviour unchanged vs 0.3.40; refusal (B3); Show all controls (B4); B6 | **PASS** | The same 26-step sequence run on 0.3.40 and 0.3.41 gave identical screen text, button states, device and channel lists, saved settings, project file values and audio-engine calls at every step (26/26), at 1366 Full, 1366 Focus and 390. Every control also works with real clicks and a real knob drag from the open bar at both sizes. A refused microphone opens the bar and shows the reason; it reopens on a second refusal; the reason clears on success and a successful Enable input never opens the bar. Also true when Chrome itself refuses (no test trick in the page) and in a browser with no microphone support. Show all controls opens both folds and the bar, all input fields visible. Show essentials only closes the folds and leaves the bar as it is (open stays open, closed stays closed): **B6 behaves as documented, not a defect**. Opening a fold by hand does not open the bar. |
| 4 | Accessibility basics | **PASS** | The toggle is a real button named "Input". Enter and Space open and close it; `aria-expanded` is right each time; focus stays on it; it shows a focus ring. Closed: Tab goes Input, Enable input, then into Echo; nothing hidden can be focused. Open: Enable input, Monitor, device, channel, Refresh inputs, trim, then Echo. The refusal reason is announced as an alert. Notes under Could 6 and 8. |
| 5 | Meters | **PASS** | With the fake microphone the Input meter moves (about 25 to 35 different levels in 2.5 s, closed or open). It does no work at all when the bar is scrolled off screen, on another tab, or when the page is hidden (zero meter readings and zero screen updates counted). Return meter keeps working on its own when only it is on screen, and rests when it is off screen. Same drawing method as 0.3.40 (no CSS animation). |
| 6 | Ten Looks, laptop and 390 px | **PASS** | I looked at every Look closed, open, input on, refused and connecting at 1366 px, Focus closed and open, and Garden at 390 px. 722 contrast measurements of bar text: all 4.5:1 or better (lowest: Sky field labels 4.71; Swiss Enable input 5.0). 320 layouts checked (14 widths, three states): nothing outside the bar, clipped, overlapping, or scrolling sideways. Phone screenshots are pixel-identical in all ten Looks (phones wear Garden). Visual judgement below. |
| 7 | Guide and lead text | **PASS, with Shoulds** | Guide line reads "open the Input bar at the top of the page"; Input trim says "(also in the Input bar)". Lead line reads "Input set-up opens from the Input bar; everything else waits under More." No text anywhere still says input controls are in Echo's More. But see Should 1 (Echo's status line) and Should 2 (Monitor). |
| 8 | Scope | **PASS** | App changes since 0.3.40 are only: the bar's markup and styles, the moved controls, Echo's grid re-fit, the two Guide lines, the lead line, the More list, version labels, the bar's open/close code, the refusal hook, Show all controls, and which box each meter watches. Nothing changed in audio, MIDI, Pads, Sequencer, Mixer, Effects, saves or the meters' drawing. `sw.js`: version only. Fonts, icons, manifest, `netlify.toml`, `preview/`: untouched. See Could 7. |
| 9 | Full suite, twice | **PASS** | Run 1: **46 of 46 PASS** (a2 passed). Run 2: **46 of 46 PASS** (a2 passed). The known unreliable a2 test did not fail in either run. Results in `check-run1/` and `check-run2/`. |
| 10 | Version and service worker | **PASS** | Title, header, footer, description, `SHMUNG_VERSION` and the cache name all say EXP 0.3.41 Bar. Starting from a browser with 0.3.40 installed: the next load after publishing showed 0.3.41; the new worker took over and the old cache was cleared; with the server off the app still opened as 0.3.41 with the bar. Runs cleanly with the Netlify cross-origin headers. |
| 11 | No dependence on the repo's name | **PASS** | `index.html`, `sw.js` and the manifest contain no address for github.io, netlify.app, github.com or the repo name. Start address and scope are `./`; the service worker, fonts and icons are all relative. The app works at any address. (Some review documents still use the old name: Could 9.) |

## Visual quality (rule 7), honestly

It passes. The bar reads as Echo's quieter sibling: same surface and hairline, the title one size below "Echo" (gold Poiret capitals in Garden), one row when closed, a flat drop-down under a single rule when open. Enable input is the one strong element and steps back to a thin outline with a small green dot once the input is on; a refusal is a coral outline and one plain sentence. It is restrained and consistent, and it does not look templated. It holds up in all ten Looks; the light ones (Sky, Neon, Primary, Swiss) are as tidy as the dark ones.

Where it is weakest, none serious: the resting meter is almost invisible in the dark Looks (Could 1); the Input trim label sits lower than its neighbours (Could 2); Monitor's box is a different tone from the fields beside it in some light Looks (Could 3).

Screenshots: `check-shots/<look>-1366-closed|open|state-on|state-blocked|state-connecting|focus-closed|focus-open.png`, `garden-390-*.png`, and `*-meter-moving.png`.

## Findings

### Must

None.

### Should

1. **Echo's status line still does the input's talking.** The line under Echo's dials (`#daybreakStatus`, `index.html` line 5534) opens with "Enable one shared input, choose its channel, then monitor or record it dry. Start the delay only when you want echoes." Those controls are now in the bar above. It also still receives every input message ("Input active: …", "Input disconnected…"), and on a refusal the reason now shows twice: in the bar and in Echo. Same text as 0.3.40, so nothing broke; it is just in the wrong place now. Visible at every size in Focus and Full (`check-shots/garden-1366-closed.png` shows the bar; the line is under Echo's dials).
2. **The Guide never says Monitor is in the Input bar.** Monitor used to sit in plain view beside Enable input; by the approved design it is now inside the drop-down. The Guide's Monitor line (5719), the quick start "Enable input, Monitor on, Start delay" (5893) and the feedback fix "switch Monitor off" (5962) all assume you can see it. A first-timer following the quick start will not find a Monitor control on the page. One phrase would fix it. "Refresh inputs" in the trouble-shooting line (5963) has the same gap.

### Could

1. **Resting meter is hard to see in dark Looks.** The track is a 6 px near-black line on a near-black bar, and its "Input" label is hidden (kept for screen readers). With no sound it reads as a divider, on phones especially (`check-shots/garden-390-closed.png`). It is obvious once sound arrives (`garden-1366-meter-moving.png`). Same track style as Echo's Return meter.
2. **Input trim label is about 15 px lower** than "Input device" and "Input channel" on laptop (`check-shots/swiss-1366-open.png`).
3. **Monitor's box is grey or cream beside white fields** in Swiss and Primary (`check-shots/swiss-1366-open.png`). The builders noted it too.
4. **After a reload with both folds remembered open**, the button reads "Show essentials only" while the bar is closed. This follows from B2 plus B4 and belongs with the open B6 decision.
5. **The refusal sentence names Chrome** ("…or Chrome could not open it") in every browser, Safari included, and does not say what to do next. Old wording, but the bar now makes it the headline.
6. **Input trim takes two Tab presses** (its knob, then an invisible slider). Every knob in the app does this, and did in 0.3.40. Not caused by the bar.
7. **Scope note.** The spec lists "meters' drawing code" as out. The drawing was not touched, but the part that decides when a meter rests was changed so each meter watches its own box. That was necessary once the meters were split, the builders reported it, and my meter probe shows it working. For the record only.
8. **Screen-reader polish.** The drop-down has no name of its own; the meter's "Input level" label is on a plain box, which most screen readers skip (the hidden "Input" label still reads); the status pill is not announced when it changes (as in 0.3.40).
9. **Review documents still use the old repo name** (`reviews/CHATGPT-PROJECT-INSTRUCTIONS.md` lines 10 to 17, `reviews/spec-machine-review/PROMPT-FOR-CHATGPT.md`, `REVIEW-BRIEF.md`). The app is unaffected.
10. **The lead line is only seen inside the "?" beside "Daybreak delay".** It was already hidden on the page itself in 0.3.40. The new wording is correct.

## Builders' claims I checked

| Claim | Result |
|---|---|
| Suite 46/46 | Confirmed (run 1; run 2 above) |
| All bar text 4.5:1 or better; lowest Sky 4.71, Swiss button 5.0 | Confirmed, same numbers |
| Same input sequence matches `main` at every step | Confirmed with my own, longer sequence |
| Phones identical in every Look | Confirmed pixel for pixel |
| Echo's status line still talks about the input | Confirmed (Should 1) |
| Start delay and Clear echoes "looked dimmed" in one phone Focus shot | Not seen; both are enabled on load in 0.3.40 and 0.3.41 alike |

## What I actually ran

- `python3 tests/run.py`, the full suite, twice.
- My own probes (scripts kept outside the repo, not committed):
  - structure and ids, old against new;
  - position, push-down and "nothing covered" at seven widths, Focus and Full;
  - fresh-load and within-visit state; Show all controls and Show essentials only;
  - keyboard and focus order;
  - the 26-step old-against-new comparison, recording screen text, control states, saved values and every audio-engine call;
  - real clicks and drags on each control;
  - four kinds of refusal, including Chrome's own;
  - meter work counted on screen, off screen, on another tab and with the page hidden, on both builds;
  - screenshots and contrast for ten Looks and five states;
  - a 320-layout clipping and overlap sweep;
  - the 0.3.40 to 0.3.41 service-worker upgrade and offline open, with the Netlify headers;
  - searches of the app for stale wording and absolute addresses;
  - a line-by-line read of the whole app diff.
- Two corrections to my own probes along the way: the page scrolls smoothly and has a sticky header, which first gave me false readings. Both were fixed and the affected checks re-run before any result above was recorded.

## Not tested

- A real iPhone or any real phone or tablet (phone results are Chrome at 390 px wide).
- Real microphones or audio interfaces; multi-channel interfaces; unplugging a device mid-use. Only Chrome's fake microphone.
- Safari and Firefox. The bar's colours use colour mixing, which current versions support; not looked at.
- Screen readers (VoiceOver, NVDA). Only the markup and keyboard were checked.
- Listening. No audio was heard; "same sound" rests on the identical audio-engine calls.
- The live Netlify and GitHub Pages sites (not reachable from here).
- Power use was not re-measured.
- Hover looks; the bar while a pad or sampler recording is running.
