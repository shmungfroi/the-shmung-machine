# Daybreak input bar — framework v1

Drafted 8 Dec 2026 by Claude (Sonnet, chat; no agents used). **Status: APPROVED 8 Dec 2026 (B1–B3 all yes; "go"). Build under way.** Branch `input-bar`, from `main` (EXP 0.3.40 Lighter). The latency meter is paused on `latency-meter` (680a609) until this is done.

```
STEP 1 · Shmung Machine EXP 0.3.41 Bar (proposed) · 8 Dec 2026
Read: CLAUDE.md ✓ REVIEWS.md ✓ USAGE.md ✓ review LOG ✓ (last entry D25) · Gate: framework, waiting for approval · Approved by: "b1 yes. b2 yes. b3 yes. go" (8 Dec)
Routing (proposed): build Fable (new UI) · independent check fresh Fable agent · unavailable: none known
Open questions touching this step: B1–B3 below
```

## 1. Aim

One bar, **"Input", at the very top of Daybreak, above the essential controls, full width**, holding every input control. Closed it shows what you need at a glance; open it drops down and pushes the rest of the page down. Today the input set-up is buried at the bottom of Echo's "More" fold and the input controls are split between Echo's header, action row and meter bank.

## 2. Decisions already made (Justin, 8 Dec, from the preview)

1. All input controls move into the bar: Enable input, Monitor, Input meter, Input device, Input channel, Refresh inputs, Input trim, and the Input status pill.
2. It opens down and pushes the page; it doesn't float over it.
3. Closed by default. Closed it shows the status, the input meter and Enable input.
4. Return level stays in Echo's More fold.
5. Phones get the same bar, full width, with the drop-down fields in one column.
6. The meter build is paused until this is done.

## 3. Scope

**In**
- New full-width bar at the top of the Daybreak page, above Echo. Moves the eight items above by their existing element ids, so what each control does is unchanged.
- Remove the "Input set-up" row from Echo's More fold; split the Input meter out of the meter bank (Return meter stays in Echo with Return level); take the status pill out of Echo's header; take Enable input and Monitor out of Echo's action row, which keeps Start delay, Clear echoes and Test sound (its grid columns re-fitted).
- Bar open/closed as a proper button (keyboard, `aria-expanded`), closed on load.
- Follows every Look (all ten), not just Garden: the preview was drawn in Garden black and gold only. Built from each Look's existing colours.
- Guide: the line that says input device is in Echo's More is reworded; Daybreak Guide text otherwise unchanged.
- Added 9 Dec 2026 (B4, "b4, yes"): "Show all controls" opens the Input bar as well as both More folds. "Show essentials only" leaves the bar as it is. The bar is still closed on every fresh load (B2). Test i9.
- Added 9 Dec 2026 (visual finish): the page's lead line no longer says everything else is under More ("Input set-up opens from the Input bar; everything else waits under More."); the unused `.db-row.db-input-setup` style rules are removed.
- Version EXP 0.3.41 Bar; tests, spec, LOG and USAGE updated.

**Out (reported, not fixed)**
- Anything in Echo, Transform, the echo picture, meters' drawing code (0.3.40), audio, MIDI, Pads, Sequencer, Mixer, Effects, saves.
- The latency meter.

**Rule:** a student who has used Daybreak before must find every input control doing exactly what it did.

## 4. Open decisions (recommendation first)

| # | Question | Recommendation |
|---|---|---|
| B1 | Focus mode (the cut-down Daybreak view): does the bar show there too? | Yes, at the top, same bar. Input is needed in performance. |
| B2 | Does the bar remember open or closed between visits? | Closed on every fresh load, as you asked; remembers within the visit only. (Echo's More fold remembers across visits, but you asked for closed.) |
| B3 | If Enable input is refused or fails, should the bar open itself to show why? | Yes, only in that case. Otherwise it never opens by itself. |

## 5. Test plan

Existing Daybreak tests that list where controls live (`DAYBREAK_ESSENTIALS`, `DAYBREAK_ECHO_IDS`) are updated to the new layout; that's a correction to the tests, noted in the report.

New tests:

| test | passes when |
|---|---|
| i1 position | at 1366 px and 390 px the bar is above Echo and its width is the full width of the Daybreak page |
| i2 closed | on load it's closed; shows status, input meter and Enable input; nothing else |
| i3 opens down | opening moves Echo's controls down by the panel's height and nothing is covered; closing puts them back |
| i4 nothing lost | each of the eight controls exists exactly once, inside the bar, and none is left in More or in the old rows |
| i5 behaviour | with the test kit's fake microphone: Enable input, Monitor, device and channel choice, Refresh inputs and trim work as on `main` |
| i6 meters | Input meter still moves with sound and stops work when hidden (0.3.40 behaviour kept) |
| i7 keyboard | the bar toggles from the keyboard, reports open/closed to assistive technology |
| i8 refused | with microphone refused, the bar opens and says why (B3) |
| i9 show all | Show all controls opens both More folds and the bar, and the input fields can be seen; Show essentials only leaves the bar as it is (B4, added 9 Dec) |

Then the full suite (a2 is the known flaky one), screenshots of all ten Looks on laptop and at 390 px for your preview (nothing visual goes live without it), one independent check by a fresh Fable agent given only this spec and the build, and your "push".

**Not tested by me:** real iPhone, real microphones or interfaces, listening.

## 6. Size and order

Size M, leaning L because of ten Looks (USAGE.md). Order: you approve this framework → build on `input-bar` as EXP 0.3.41 Bar, pushed at milestones → self-check → preview screenshots for you → one independent check → your "push". Then the meter resumes, rebased onto this and renumbered (both batches would otherwise be 0.3.41).

## 7. Noticed, not acted on

- The existing layers of Daybreak style rules stack up (several `:root:root #tab-daybreak …` overrides for the action row and the input routing). The build has to work with them without rewriting them.
