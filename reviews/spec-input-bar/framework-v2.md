# Input bar tidy — framework v2

Drafted 9 Dec 2026 by Claude (Sonnet, chat). **Status: APPROVED 9 Dec 2026 ("Go", all of F1-F5 as recommended). Build under way. Branch `input-bar-fixes`, from `main` (EXP 0.3.41 Bar, fef64ca).**
**Progress (9 Dec 2026):** part 1 built by Opus (self-check): S1, S2, C5, C8, C9, F1, F4 version, tests i10, i11, i14 (LOG R4). Part 2 built by Fable (self-check): C1 resting meter track, C2 Input trim label, C3 Monitor box, tests i12, i13, suite 51/51 twice, screenshots of all ten Looks in tests/reports/input-bar/shots-tidy/ (LOG R5; report tests/reports/input-bar/TIDY-BUILD-REPORT.md). Part 3 by Opus (self-check), on Justin's word: Echo's Return meter given the same meter markup as the Input meter, test i15, review docs point at Netlify with GitHub Pages as backup; suite 52/52 (LOG R6). Independent check by a fresh Fable agent done 10 Dec: READY WITH SHOULDS (LOG R7). **10 Dec: Justin applied all recommendations (LOG D9): B7 kept (CLOSED), C13 HTTPS wording, C14 stale Echo line, outline-only track kept; built as part 4 by Opus (self-check), test i10b (LOG R8).** **13 Dec: part 5 built by Fable (self-check), the header / version-label nudge (C15): the phone half is fixed, test i16 (LOG R9); the tablet half cannot be fixed by styling the label and is OPEN as C15b for Justin's call.** Still to do: his answer to C15b, then the push to `main` he asked for.
Source: the independent check of 0.3.41 Bar (tests/reports/input-bar/INDEPENDENT-CHECK.md): READY WITH SHOULDS, 2 Shoulds, 10 Coulds, no Musts.
Justin's instruction (9 Dec): "Fix the should and the coulds".

```
STEP 2 · Shmung Machine EXP 0.3.41.1 Bar tidy (proposed) · 9 Dec 2026
Read: CLAUDE.md ✓ REVIEWS.md ✓ USAGE.md ✓ review LOGs ✓ · Gate: framework, waiting for approval
Routing (proposed): wording, Guide and accessibility Opus · visual finish (C1-C3) Fable · independent check fresh Fable agent that did not build it
If Fable's usage runs out: stop and wait for it, no half-cocked visual work (Justin, 8-9 Dec)
```

## 1. Aim
Close everything the independent check found that is worth closing, without touching how any input control behaves.

## 2. What gets fixed (all of it, unless you say otherwise below)

| id | from the check | fix | kind |
|---|---|---|---|
| S1 | Echo's status line still tells you to enable input, choose channel and monitor, which now live in the bar | Idle line says the delay and points up: "Start the delay when you want echoes. Input set-up is in the Input bar above." (see decision F1 for the refusal message) | words |
| S2 | Guide never says Monitor and Refresh inputs are in the Input bar (Monitor line, quick start, feedback fix, "Input won't connect") | Add "in the Input bar" to those four lines | words |
| C1 | Resting meter is almost invisible in dark Looks | Lift the bar's resting meter track so it reads as a meter with no sound, in every Look (bar only; see F2) | visual |
| C2 | Input trim label sits about 15 px lower than its neighbours on laptop | Align it with Input device and Input channel | visual |
| C3 | Monitor's box is grey or cream beside white fields in Swiss and Primary | Match the fields' tone in every Look | visual |
| C5 | Refusal sentence says "Chrome" in every browser and gives no next step | Browser-neutral, with the step: allow the microphone in the browser's site settings, then Refresh inputs | words |
| C8 | Screen-reader polish: drop-down has no name; meter label on a plain box; status pill not announced | Name the drop-down "Input set-up"; put the meter label on a proper meter element; announce status-pill changes politely | markup |
| C9 | Review docs still use the old repo name | Update `reviews/CHATGPT-PROJECT-INSTRUCTIONS.md`, `PROMPT-FOR-CHATGPT.md`, `REVIEW-BRIEF.md` to `the-shmung-machine`. The copy of the instructions inside ChatGPT's project is separate; you'd paste the new version there | docs |
| C11 (added 9 Dec, D8) | Echo's Return meter has the same screen-reader gap as the Input meter (label on a plain box) | Same fix as C8: a proper meter element and name; markup only, no visual change. Supersedes F2's "Echo untouched" for this change only | markup |
| C12 (added 9 Dec, D8) | Review docs still treated GitHub Pages as the main link and Netlify as an old upload | Netlify is the main link, GitHub Pages the identical backup, in the three review docs | docs |
| B7 (closed 10 Dec, D9) | The refusal sentence says "then tap retry" but the Guide's "Input won't connect" line stopped at Refresh inputs | Keep the sentence; the Guide line now ends "…tap Refresh inputs in the Input bar, then tap retry (Enable input again)." | words |
| C13 (added 10 Dec, D9; check's Could 8) | "This browser cannot open an audio input here. Use HTTPS or localhost." meant nothing to a student | Now "This page can't use the microphone here. Open the Shmung Machine from its https:// link in Safari or Chrome." Shown once, in the bar only; button and its label unchanged | words |
| C14 (added 10 Dec, D9; check's Could 1) | Start delay or Test sound pressed while "Connecting…", then the microphone refused: Echo's line went back to an older line although the delay was running | Echo's line goes back to what it said before "Requesting…" only if nothing else wrote to it since; otherwise the newer message stays | logic (one line) |
| C15 (added 10 Dec, D9; check's Could 4a) | On a phone in Daybreak Focus the title sat about 20 px left of centre, because the longer version label set the width of the title block | Where the top bar stacks (720 px and narrower, Daybreak Focus) the label is centred over the title on one line and no longer sets the block's width; the title is back where `main` had it (3.0 px left of the middle, as on `main`). Label wording, size, weight, colour unchanged. 7 lines of header styling | visual |
| C15b (OPEN, 13 Dec; check's Could 4b) | In Full Machine between 761 and 965 px the top bar is 12 px (one label line) taller than `main` at about half of the widths, iPads at 810, 820 and 834 px included | **Not fixed, needs Justin's call.** The title sits in a narrow column there and the label wraps, on `main` too (1 to 5 lines). The longer label needs one more line. No styling can give the bar `main`'s height while the label stays whole and the same size. Choices: (1) leave it; (2) a shorter label; (3) cut the label with "…" at those widths; (4) tidy the tablet top bar as its own job (recommended, later) | visual |

## 3. Not fixed, with reasons (tell me if you disagree)

| id | why |
|---|---|
| C4 (button says "Show essentials only" while the bar is closed, after a reload with folds remembered open) | It follows from B2 and B4 and is the open B6 question. I recommend leave as is: the label describes the folds, and nothing is wrong. Answer B6 below to close it |
| C6 (Input trim takes two Tab presses) | Every knob in the app does this, and did before the bar. Out of scope; a separate keyboard batch if you want it |
| C7 (the code deciding when each meter rests was changed) | Not a defect: needed once the meters were split, and verified. Recorded in the spec, nothing to fix |
| C10 (lead line only visible inside the "?") | Same as 0.3.40, by existing design. I'd leave it unless you want it on the page itself |

## 4. Decisions for you (recommendation first)

| # | Question | Recommendation |
|---|---|---|
| F1 | When the microphone is refused, the reason shows in the bar and again in Echo's status line. Show it in the bar only? | Yes, bar only. "Input active / disconnected" messages stay in Echo's line as they are, since they're useful while you're looking at Echo |
| F2 | Lift the resting meter track in the bar only, or also Echo's Return meter (same style)? | Bar only; Echo's track stays as it is (its markup fix is C11, D8) |
| F3 | B6: should "Show essentials only" also close the Input bar? | No, leave it (closes C4) |
| F4 | Version label | EXP 0.3.41.1 Bar tidy, so the paused latency meter keeps 0.3.42 |
| F5 | Skip C4, C6, C7, C10 as above? | Yes |

## 5. Test plan
New tests i10-i14, plus the existing suite:

| test | passes when |
|---|---|
| i10 status line | Echo's idle line no longer mentions enabling, channel or monitoring; a refusal shows once, in the bar only (F1) |
| i11 guide | the four Guide lines say the control is in the Input bar; no line sends you to Echo's More for input |
| i12 alignment and tone | in all ten Looks at 1366 px: Input trim label top is within 1 px of the other two labels; Monitor's box background matches the fields |
| i13 meter | in all ten Looks the resting meter track has at least 3:1 contrast against the bar; the moving meter still works and still does no work off screen |
| i14 wording and markup | the refusal text has no browser name and names the next step; the drop-down has an accessible name; the meter label is on the meter; the status pill is a polite live region |
| i15 return meter (added 9 Dec, D8) | the Return meter has a meter role and name, its value follows returning sound, it does no work off screen or hidden, and the Input meter is unaffected |
| i10b stale Echo line (added 10 Dec, D9) | with the test kit's fake microphone held at "Connecting…": Start delay, then refused, and Test sound, then refused, both leave Echo's line on the delay's newer message (never blank, never "Requesting…"), the refusal shows once in the bar only, the delay button still says Stop delay; a plain refusal still restores the earlier line |
| i16 top bar (added 13 Dec, C15) | Full Machine and Daybreak Focus, ten Looks, 20 widths from 320 to 1920 px: the top bar is exactly as tall as on `main` (heights measured on `main` and stored in the test); on a phone in Focus the title's centre is within 1 px of `main`'s and the label is whole, one line, centred, on screen and clear of the title. C15b's band (Full Machine, 761 to 965 px) is held to "main's height or exactly one label line more" until Justin decides |

Then: the full suite twice, screenshots of all ten Looks (laptop and 390 px) for your preview before anything goes live, one independent check by a fresh Fable agent that did not build it, then your "push".

**Not tested by me:** real iPhone, real microphones, Safari and Firefox, a real screen reader, listening.

## 6. Size and order
Size S to M (USAGE.md). Order: you approve this framework → Opus does S1, S2, C5, C8, C9 and the tests → Fable does C1-C3 and the screenshots → your preview → independent check → your "push" → USAGE.md row.
