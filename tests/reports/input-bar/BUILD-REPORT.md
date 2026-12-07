# EXP 0.3.41 Bar — structural build report

8 Dec 2026 · branch `input-bar` · spec `reviews/spec-input-bar/framework-v1.md` (approved: "b1 yes. b2 yes. b3 yes. go"; split: "ok go with your rec")

Built by: one Opus 5.5 agent (structure only). No other agents or models used. Every check below is a **self-check** by the builder. The visual finish for all ten Looks, the preview screenshots for Justin and the **independent check** are still to do (Fable, after 9 Dec 2pm Sydney).

Note on commit attribution: the brief asked for a "Claude Sonnet 5.5" co-author line. The model that did this work was Opus 5.5, so the commits say Opus 5.5.

## Commits

| commit | milestone |
|---|---|
| `698749a` | bar markup, plain CSS, toggle, B3, each meter watched in its own box, version label |
| `7cb3e9d` | tests i1–i8; a3 lists updated. **The app files tested by the full suite are at this commit.** |
| (this commit) | this report and the screenshots. No app files changed. |

## What changed

**index.html** (line numbers are in the new file)

| where | change |
|---|---|
| 268, 2457, 4696, 5969, 5978 | version label EXP 0.3.40 Lighter → EXP 0.3.41 Bar (meta description, title, header, footer, `SHMUNG_VERSION`) |
| 1522, 1886, 1909, 1919 | older Echo action-row layers re-fitted from five columns to three (base, Focus); Focus 2-column rule now lets the last button span |
| 4425 | 0.3.35 layer: action row `1.1fr .95fr .8fr` (was five columns) |
| 4589 | the ≤860 px rule `#daybreakMicBtn{grid-column:1/-1}` removed (comment left in its place) |
| 4600 | ≤760 px: Start delay now spans the row, Clear echoes and Test sound share the row below (was `grid-column:auto`) |
| 4650–4688 | new CSS section "EXP 0.3.41 input bar", at the end of `<style id="daybreak-035">` (after every other Daybreak rule, so nothing above it was rewritten) |
| 5412–5446 | new `<section id="daybreakInputBar">` between the page line and Echo: head (toggle "Input", status pill, Input meter, Enable input) and the drop-down panel (problem line, Monitor, Input device, Input channel, Refresh inputs, Input trim + readout, help line) |
| 5458–5502 | Echo: status pill out of its header; Enable input and Monitor out of the action row; Input meter out of the meter bank (bank label now "Echo return level"); More's list loses "· Input set-up"; the Input set-up row removed from More |
| 5682–5683 | Guide: "open Echo's More" → "open the Input bar at the top of the page"; Input trim "(also under More)" → "(also in the Input bar)" |
| 9111–9128 | `setDaybreakInputBar(open)` and `showDaybreakInputProblem(text)`; `setInputButtonState` calls it: a "blocked" state opens the bar and writes the reason into it; any other state clears the reason. The old status line under Echo still gets the same text as before. |
| 9155–9167 | meters: each meter's own box is watched (`.db-input-meter` for Input, `.daybreak-meter-bank` for Return); a meter works only while its own box is on screen. 0.3.40's drawing (scaleX, smoothing in code, write only on visible change, nothing while hidden) is unchanged. Without this the Input meter would have stopped whenever Echo's Return meter scrolled off screen, and run while the bar itself was off screen. |
| 9911 | toggle click listener |

**sw.js** lines 1, 5: label and cache name `shmung-EXP-0.3.41-Bar`.

**preview/**: not touched. 0.3.40 didn't change it either (it is still an old 0.3.33 copy, as already noted in the machine-review LOG).

**tests/run.py**: `VERSION` (line 22); a3 lists and steps (1415–1430, 1449–1453, 1464–1465, 1481); new helpers and tests i1–i8 (1630–1906).

All ten moved elements keep their ids. No JS that drives them was changed. The only new ids are `daybreakInputBar`, `daybreakInputToggle`, `daybreakInputTitle`, `daybreakInputPanel` and `daybreakInputProblem`.

## Spec check (self-check)

| spec item | result | evidence |
|---|---|---|
| §1 one full-width bar titled "Input" at the top, above Echo | PASS | i1: first section of the Daybreak page, same width as Echo and the page, at 1366 and 390 px, Focus and Full Machine |
| §2.1 all input controls move into the bar | PASS | i4: 10 ids, one copy each, all inside the bar |
| §2.2 opens down and pushes the page, not an overlay | PASS | i3: Echo moves down exactly the panel's height (175 px laptop, 399 px phone), nothing covers Start delay, back on close; panel is in the page flow |
| §2.3 closed by default; closed shows status, meter, Enable input | PASS | i2 |
| §2.4 Return level stays in Echo's More | PASS | i4 |
| §2.5 phones: same bar, full width, fields in one column | PASS | i1, i3; screenshot `garden-390-open.png` (the existing ≤760 px rule already makes the fields one column) |
| §3 Input set-up row gone from More; status out of Echo's header; Enable input and Monitor out of the action row; Echo keeps Start delay, Clear echoes, Test sound; grid re-fitted | PASS | i4; a3; screenshots |
| §3 Input meter split from the bank, Return meter stays in Echo | PASS | i4, i6 |
| §3 proper button, keyboard, aria-expanded, closed on load | PASS | i7, i2 |
| §3 follows every Look, built from each Look's colours | PART | only Looks' existing tokens used (`--db-pad`, `--db-rule`, `--s-strong`, `--ink`, `--module`, `--coral`…); no hard-coded colours. Looked at Garden and Swiss only. The ten-Look finish is Fable's. |
| §3 Guide line reworded | PASS | i4 |
| §3 version EXP 0.3.41 Bar | PASS | b9 |
| B1 bar in Focus mode | PASS | i1, i2, screenshots |
| B2 closed on every fresh load, remembered within the visit only | PASS | i2: stays open across tab switches and Focus/Full; nothing written to storage; closed after reload |
| B3 opens itself only when Enable input is refused or fails, and says why | PASS | i8 (refusal opens it, reason shown with `role="alert"`); i5 and i8 (a successful Enable input never opens it) |
| §3 rule: every input control does exactly what it did | PASS | i5; plus an extra self-check (not in the suite): the same 11-step input sequence (load, enable, change device, channel, Monitor, trim, Refresh, save project file, disconnect, refused) run on `main` and on this build gave identical status, button, help-line, status-line, toast and saved values at every step (11/11) |
| §3 keep 0.3.40 meter behaviour; meter in the closed bar counts as visible | PASS | i6: moves on the closed bar and the open bar, rests while scrolled off screen and while another tab is showing, starts again on return; scaleX, no CSS animation |

## Tests

Full suite on `7cb3e9d` (Chrome 158 headless, `REPORT_BATCH=input-bar`): **45 of 45 PASS** (37 existing + 8 new). a2 (the known unreliable echo-picture test) passed this run. Results: `tests/reports/input-bar/RESULTS.md`.

New tests (spec §5):

| test | what it checks |
|---|---|
| i1.input_bar_on_top_full_width | first section of the page, above Echo, same width as Echo and the page: 1366 and 390 px, Focus and Full Machine |
| i2.input_bar_closed_on_load_and_shows_the_glance | closed on load (Focus and Full); closed bar shows exactly the toggle, status, meter and Enable input; stays open across tabs and Focus/Full; no storage written; closed after reload |
| i3.input_bar_opens_down_pushing_the_page | head stays put; panel opens below it; Echo and its buttons move down by the panel's height; no overlap; Start delay not covered; back on close (1366 and 390 px) |
| i4.every_input_control_once_inside_the_bar | 10 input ids once each, inside the bar, none left in Echo, More, action row, meter bank or header; Echo keeps its three buttons, Return meter, Return level; Guide reworded |
| i5.input_controls_work_from_the_bar | with the fake microphone: Enable input, device change (input reopens on it), channel, Monitor (real click), trim, Refresh inputs, project file holds the four input settings, disconnect resets Monitor |
| i6.input_meter_moves_and_rests_when_hidden | see spec check above (1366 and 390 px) |
| i7.input_bar_keyboard_and_screen_reader | real `<button>` named "Input" with `aria-controls`; reached by Tab; Enter opens, Space closes, `aria-expanded` follows; Tab then goes Enable input → Monitor → Input device |
| i8.input_refused_opens_the_bar_and_says_why | microphone refused → bar opens, reason shown in it; allowed on retry → reason cleared; later successes leave a closed bar closed |

Existing tests changed (corrections to the new layout, as the spec says):

- `DAYBREAK_ESSENTIALS`: `daybreakMonitor` removed. Monitor is now in the bar's drop-down, so a first-timer no longer sees it (Enable input still shows on the closed bar).
- `DAYBREAK_ECHO_IDS`: `daybreakMicBtn` and `daybreakInputDevice` removed (now in the bar); `daybreakOutputMeter` added (the Return meter must stay in Echo).
- New lists `DAYBREAK_INPUT_IDS`, `DAYBREAK_INPUT_CLOSED`, `DAYBREAK_INPUT_OPEN`. a3 now also checks every input id is inside the bar and that the bar comes before Echo.
- a3 "every control reachable with both folds open" and the phone "nothing off the side" check now open the Input bar too, because Show all controls no longer reveals the input fields (see first finding below).
- `VERSION` → "EXP 0.3.41 Bar".

How the refusal is made in i8: the test browser's fake permission prompt always allows, so i8 replaces `getUserMedia` in the page with one that refuses (`NotAllowedError`). That is the app's own refusal path. A real Chrome or Safari "Block" was not tried.

## Hooks left for the visual finish

All in the CSS section headed `EXP 0.3.41 input bar` (index.html 4650–4688). Put the per-Look finish there.

- `#daybreakInputBar` / `.db-input-bar` (`.is-open` added while open). It is also a `.panel`, so it already takes each Look's panel surface.
- `.db-input-head`: the closed row. Grid: toggle | status | meter | Enable input. On phones: toggle and status, then meter and Enable input on full-width rows.
- `#daybreakInputToggle` / `.db-input-toggle`, with its `::after` chevron (rotates when `aria-expanded="true"`), and `.db-input-title`.
- `.db-input-meter`: the Input meter's box. Keep this class: the meter code watches it.
- `#daybreakInputPanel` / `.db-input-panel`: the drop-down (uses `hidden`).
- `#daybreakInputProblem` / `.db-input-problem`: the refusal reason (uses `--coral`).
- `.db-input-monitor`: the Monitor toggle.
- `.db-echo .daybreak-meter-bank`: Echo's bank now holds only the Return meter, set to one full-width column.

Screenshots (plain, not polished) in `tests/reports/input-bar/shots/`: Garden at 1366 px in Full Machine, closed and open; 1366 px Focus, closed, open and refused; 390 px closed and open.

## Not run or not tested

- The visual finish of all ten Looks. Only Garden and Swiss were looked at, to check the structure. No per-Look styling was done.
- Preview screenshots of all ten Looks for Justin (§5). Not done; Fable's part.
- The independent check. Not done; Fable's part.
- A real iPhone or other real phone; real microphones or interfaces; a real browser "Block" permission; listening.
- Screen readers. i7 checks the markup (`<button>`, `aria-expanded`, `aria-controls`, `role="alert"`), not VoiceOver or NVDA.
- The 0.3.40 power measurement was not re-run. Meter work per frame is unchanged, apart from one extra set lookup per meter.

## Noticed, not fixed

1. **Question for Justin: Show all controls.** It opens both More folds, as before. The input fields used to sit in Echo's More, so it used to show them; now it doesn't, and it doesn't open the Input bar. B3 says the bar "never opens by itself" otherwise. A student pressing *Show all controls* is not the bar opening by itself, but the spec doesn't decide it. Options: (a) leave as built; (b) Show all controls also opens the bar, and Show essentials only closes it. Recommendation: (b). The button's name promises all controls. Not built until he decides.
2. **Header lead:** the page's lead still says "Everything else waits under More". The input set-up is no longer under More. Not changed: the spec allowed only the one Guide line.
3. **Echo status line:** `#daybreakStatus` ("Enable one shared input, choose its channel, then monitor…") now talks about controls that sit in the bar above. Unchanged; it still gets the same messages as on `main`.
4. **Dead CSS:** the `.db-row.db-input-setup` rules (index.html ~4518–4519 and ~4627) no longer match anything. Left in place so the stacked layers weren't rewritten. Safe to remove later.
5. **Refused state in Garden:** the Enable input button reads "Permission blocked · retry" but stays gold (Garden's button colour overrides the coral "blocked" style). Existing behaviour, not caused by this build; worth a look in the finish.
6. **Swiss:** the open panel picks up a grey background from the Look's panel rules. Left for the finish.
7. **Phones:** the toggle fills its column, so the chevron sits at the right edge of the "Input" cell rather than next to the word. This gives a big tap target. Left for the finish to decide.
8. The latency meter branch (`latency-meter`) is also numbered 0.3.41. It needs renumbering when it resumes, as the framework says. Not touched.
9. GitHub reports the repo has moved to `shmungfroi/the-shmung-machine`. Pushes still work through the redirect.

## Draft USAGE.md row (not added to USAGE.md)

| 8 Dec 2026 | 0.3.41 Bar (structure) | Input bar at the top of Daybreak: controls moved by id, grid re-fit, B1–B3, meters per box, tests i1–i8 + a3 corrections | M | ~1 agent session | 1 full (45/45) + ~4 targeted + 1 main-vs-bar behaviour comparison | none yet (Fable finish + independent check to come) | Opus | on `input-bar`, not pushed to main | split structure from visual finish when the design model is unavailable; watch shared visibility observers when moving meters apart |
