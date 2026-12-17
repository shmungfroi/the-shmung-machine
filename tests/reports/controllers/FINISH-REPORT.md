# EXP 0.3.43 Controllers — visual finish report

18 Dec 2026. Branch `controllers`. Done by one Fable agent (Fable 5.2, `claude-fable-5-2`) on top of the Opus build at `4159345` (`BUILD-REPORT.md`). Every check below is a **self-check** by the agent that made the changes. No independent check has been run, no other model or agent was used, and nothing was pushed to `main`. Rule 6 still applies: Justin looks at the pictures in `finish/` before any push.

Code commit: `b470a16` (the full suite ran on it). Later commits carry only this report, the spec, the log and the pictures.

## What changed, in plain words

### A. The MIDI menu's controller manager

1. **Learn and Panic are the first row**, straight under the MIDI button. Panic is in the same place whether one controller is listed or five, so a hand can find it without reading. It carries a small red square and a red-tinted outline; the word stays the normal colour. Nothing flashes.
2. **Each controller is a short block, ruled off with a hairline, not a box.** Top line: activity light, name, and an On/Off switch at the right with the word beside it. Under the name, one status line and the unused ports. Then one row: Channel, Full level, Forget.
3. **The activity light is a small dark lens.** It lights in the Look's own green with a thin ring for as long as the controller is sending, then fades over about a quarter of a second. Idle, it is nearly invisible.
4. **A controller that is switched off** keeps its place but its name and the word "Off" go quiet.
5. **Learn** shows a small lamp that fills and pulses slowly while Learn is on (still when the device asks for reduced motion).
6. **Turn MIDI off** sits at the foot, quieter than the rest.
7. Everything you press is **44 px tall**. No text is under **12 px**. Keyboard focus is a 2 px ring in the Look's ink colour on every control. Text contrast is at least 4.5:1 in every Look (table below).
8. It works at phone width (Garden): same layout, nothing cut off, no sideways scroll.

Every colour is one the Look already has (ink, muted, line, its green and red). No gradient, blur, glow or emoji was added.

### B. The 1–8 index numbers

Plain 12 px numerals in the Look's own type and muted colour, like the numbers printed beside a row of encoders. One placement rule, three cases:

| Where | Controls |
|---|---|
| On the control's label line, at the right | Time, Feedback, Echo level (beside the "?"), Character, and each mixer strip's name |
| Just left of the knob | HPF, LPF, Width, and the Synth's eight |
| Hanging in the margin left of the label | Whole Daybreak output (Return level), because its right-hand end holds the dB readout |

Which controls are marked, and their numbers, are unchanged.

**Crowding fixed, and more than B23 reported.** The builder had looked at Garden with More closed. Measured on the builder's commit: marker 6 on the Synth overlapped the word "Resonance" (B23), markers 5, 6 and 7 on Daybreak sat on top of their own knobs, and marker 8 sat on top of the "-4 dB" readout. All five are clear now. On the phone layout, marker 1 sat on the "?" bubble, marker 3 on its knob and marker 8 was cut off by the panel edge; the phone has its own three positions.

One small change to where the number is attached: on a mixer strip it now hangs from the name block instead of the whole strip head, so it lines up with the name whether the strip has one, two or three lines under it (F16).

### C. The pick-up hint (builder's B12)

When a knob or fader has woken and is waiting to pick up, a small tag appears directly under the on-screen control: an arrow and **"Turn up to pick up"** or **"Turn down to pick up"**. On a narrow control (a Synth knob cell, a mixer strip) the tag shows the arrow and "Turn up" / "Turn down"; the whole sentence is still there for screen readers. The arrow nudges gently in the direction to turn (still under reduced motion).

- It floats over the page, so **nothing moves** when it appears (test c21 compares every label, knob and button position on the Daybreak page before, during and after).
- It goes **the moment the control is picked up**, and when the knob falls asleep, when the controller is switched off or unplugged, and on Turn MIDI off.
- **How it is hooked.** One new display function, `ctlHint`, called from two places the builder's code already has: in `ctlAbsolute`, right after the existing "has it picked up yet?" line (show it if not, take it away if so), and at the top of `ctlSleep` (take it away). It reads the waiting state and never writes a value. The lines that decide when a control wakes, picks up, is followed or sleeps are unchanged. Showing the tag costs about 1 ms once per wait (measured, 12 runs: 0.7 to 2.5 ms).
- The on-screen control also gets `data-ctl-pickup="up"` or `"down"` while waiting, so a later design could style the knob itself.

### D. Words

Every new user-facing string, before and after. Five changed, three added (two tooltips and the hint), four Guide sentences edited. For approval (F14).

**MIDI menu**

| Where | Before | After |
|---|---|---|
| Button | Learn / Learn on | unchanged |
| Button | Panic | unchanged |
| Button | Turn MIDI off | unchanged |
| MIDI button, two or more on | MIDI: 2 controllers | unchanged |
| Note, controllers listed | Every controller that is on plays at the same time. | unchanged |
| Note, none listed | No controller found. Plug one in: it appears here. | unchanged |
| Status line, Push 2 and MPK49 | Ready to play: layout built in | **Ready to play, no setting up** ("layout built in" is our word, not a student's; the Guide already says "ready to play with no setting up") |
| Status line, any other controller | Plays the MIDI target | **Plays the MIDI target in Project & tools** (says where the MIDI target is) |
| Status line, after Learn | · 3 learned | unchanged |
| Unused ports | Also on this controller: Akai MPK49 Port 2, Akai MPK49 Port 3 | **Other ports, not needed: Port 2, Port 3** (the old line did not say what the names were or whether to do anything; the controller's name is no longer repeated) |
| Switch | On / Off | unchanged |
| Label | Channel (All, 1 to 16) | unchanged |
| Tick box | Full level | unchanged; **new tooltip: "Every pad hit plays at full strength"** |
| Button | Forget | unchanged; **new tooltip: "Forget everything this controller has learned"** |

**Notices (toasts)**: all unchanged.

| When | Words |
|---|---|
| Enable MIDI | MIDI enabled |
| Enable MIDI, nothing plugged in | MIDI enabled. No controller found yet: plug one in. |
| Turn MIDI off | MIDI off |
| Learn switched on | Learn is on: touch a control on screen, then move or press a control on your controller |
| A control touched | Now move or press a control on your controller for (name) |
| Mapped | Learned: (name) |
| Learn switched off | Learn is off |
| Forget | Learned controls cleared for (controller) |
| Panic | Panic: every note released |
| Safari or any browser with no MIDI | This browser has no MIDI for web pages (Safari has none). Use Chrome or Edge on a computer. |

**Pick-up hint (new)**: "Turn up to pick up" · "Turn down to pick up" (narrow controls show "Turn up" · "Turn down").

**Guide, "Keys & MIDI"**: four sentences changed, the rest as the builder wrote it.

| Before | After | Why |
|---|---|---|
| Push 2: … the eight knobs above the screen change the page you're on (small numbers 1 to 8 show which controls) | … the eight knobs above the screen **work the eight main controls of the page you're on** (small numbers 1 to 8 show which) | "change the page you're on" reads as "switch pages" |
| MPK49: … the eight knobs change the page you're on, faders 2 to 8 … | … the eight knobs **work the same eight controls**, faders 2 to 8 … | same |
| MPK49: Its pads play by note number for now. | Its pads **aren't matched to the pads on screen yet: use Learn to place them.** | "by note number" is jargon and gives the student nothing to do (F17) |
| Once you move one, it takes over when it reaches the place the control on screen is set to. | (same) **Until then a small tag under that control says which way to turn.** | the hint is new |

No em dash in any of these. Australian spelling throughout.

## Item-by-item self-check

| Item | Result | How checked |
|---|---|---|
| A. Uses the menu's own language in every Look | MEETS | pictures of the open menu in all ten Looks at 1366 px looked at, plus Garden and Swiss at 1100 px and Garden at 390 px |
| A. 44 px touch targets | MEETS | measured in ten Looks at 1366 × 900 and 1100 × 800, and Garden at 390 × 844 (`tests/tools/controllers_audit.py`) |
| A. No text under 12 px | MEETS | measured, same runs: smallest 12 px |
| A. Text contrast at least 4.5:1 in every Look | MEETS | measured, table below |
| A. Visible keyboard focus | MEETS | 2 px ring confirmed by computed style on the switch, Channel and Full level; looked at on Panic (five Looks) and on the switch, Channel and Full level (Garden, Sky). The rule is the same in every Look; the other Looks were not looked at for focus |
| A. Activity light quiet when idle | MEETS | looked at idle in ten Looks; lit in Garden, Sky, Swiss, Dark, Reggae |
| A. Panic findable without shouting | MEETS, with F1 and F2 for Justin | looked at in ten Looks |
| B. Quiet, legible, consistent numbers | MEETS | every marked control on Daybreak (More open), Synth and Mixer looked at in all ten Looks at 1366 px; Garden and Swiss at 1100 px; Garden at 390 px |
| B. No overlap or clipping | MEETS | measured in ten Looks at both laptop sizes and Garden phone: each number against every word, knob, button and field on its page, and against every scrolling parent. The same measurement run on the builder's commit reports the five overlaps listed above, so it does catch them |
| B. Marked controls and numbering unchanged | MEETS | c10 |
| C. Hint appears while waiting, right direction, gone at pick-up and at sleep, no layout shift | MEETS | c21 |
| C. No change to when or how values are applied | MEETS | the two call sites only show or remove the tag; c9, c9b, c9c, c10, c11 pass in the full run (see the note on c9b below) |
| D. Words | DONE, for approval | table above; c19 and c20 |
| Hard rule: nothing shown with no controller or MIDI not enabled | MEETS | c18 |
| Hard rule: no sound, MIDI or save change | MEETS | full suite including r10 (same sound) and c17 (nothing in the project file) |
| Hard rule: no browser pop-ups, students as codes | MEETS | none added; c20 counts dialogs |

### Contrast, measured (lowest value found in each Look, 1366 × 900; 1100 × 800 gave the same figures)

| Look | Menu text | Numbers on Daybreak | on Synth | on Mixer | Hint |
|---|---|---|---|---|---|
| Garden | 8.0 | 7.6 | 7.3 | 7.3 | 15.4 |
| Studio | 6.7 | 6.5 | 6.0 | 6.0 | 14.9 |
| Sky | 6.6 | 5.9 | 5.4 | 5.3 | 14.9 |
| Neon | 7.8 | 8.1 | 8.1 | 7.4 | 16.7 |
| Dark | 10.9 | 10.1 | 8.7 | 8.7 | 17.3 |
| Storm | 11.2 | 10.3 | 8.6 | 8.6 | 17.0 |
| Reggae | 9.7 | 8.8 | 7.2 | 7.2 | 15.0 |
| Primary | 7.8 | 8.3 | 7.7 | 7.1 | 17.2 |
| Swiss | 7.2 | 7.6 | 6.7 | 6.3 | 16.7 |
| Regal | 10.3 | 9.4 | 8.0 | 8.0 | 15.8 |

Garden at 390 × 844: menu 8.0, numbers 7.3 to 7.6, hint 15.4. The measurement composites each element's colour over the solid backgrounds behind it; it does not see background pictures.

## Design checker (self-check)

`check_design.py index.html --lab shmung`: **25 PASS, 2 FAIL, 12 WARN**. The same run on the builder's commit `4159345` gives the same 25, 2 and 12, line for line. **Nothing new.**

Already there before this pass (not fixed, outside A to D):
- FAIL: retired colour `#c8473b` once. FAIL: one browser `confirm` call.
- WARN: no shared-layer marker; other fonts named in font stacks; 349 colours outside the family (the Looks and pads); 149 gradients; no number-diamond trace; no `light-dark()` pairs; a 42 px button height; text sizes under 12 px (8 to 11.5 px, none of them in the manager, the numbers or the hint); no print rules; no brand line; capitals in the version line; glassy blur panels.

## Full suite

- **Full suite, commit `b470a16`** (`CHROME=/usr/bin/google-chrome REPORT_BATCH=controllers python3 tests/run.py`, headless Chrome, nothing else running on the machine): **88 of 88 PASS** (`RESULTS.md`). That is the builder's 87 (84 in the first build plus c9b, c9c and c7b) and the new c21. Both tests known to be unreliable passed (a2, b3.cold_start_light_save_keeps_kit), and so did r10 (same sound) and c18 (nothing new without a controller). Self-check.
- `index.html`, `tests/run.py`, `tests/instrument.js` and `sw.js` are byte-for-byte the same in the final commit as in `b470a16`; only the report, spec, log and pictures were added after the run.
- Earlier, while working: one run of the 24 controller tests gave 23 of 24 (c9b failed once, see below); c9b was then run five more times (twice alone, three times with c9 and c9c) and passed every time.

## Questions for Justin

- **F1** Learn and Panic are now the first row of the manager, above the controller list, so Panic never moves. Keep there, or back at the foot?
- **F2** Panic is marked by a small red square and a red-tinted outline; the word stays the normal colour. Enough, or stronger?
- **F3** On/Off is a switch in the Look's ink colour with the word beside it. Keep?
- **F4** The activity light is green in every Look (the hardware convention). Keep green, or use each Look's accent colour?
- **F5** Controllers are ruled off with hairlines, not boxed. Keep?
- **F6** Everything in the manager is 44 px tall and 12 px or more, as asked. The rows above it in the same menu (Undo, Redo, the MIDI button) are 28 px with 11.5 px text, as on `main`. Leave them, or bring them up in a later job?
- **F7** "Channel" is in sentence case at 12.5 px, to sit beside "Full level". The menu's other labels are 10.5 px small capitals, under the 12 px floor. OK?
- **F8** Number placement rule (label line at the right; left of a small knob; in the margin for Return level). On the Synth that puts each number beside its knob, not in a corner. Keep?
- **F9** Numbers are the Look's muted colour, 12 px, semi-bold (contrast 5.3 to 10.3). Quiet enough, or too quiet?
- **F10** The hint sits directly under the control. On a Synth knob and a mixer fader that covers the value readout while you wait. Keep, or put it somewhere else?
- **F11** The hint says "Turn up" for faders as well as knobs. Keep one phrase, or "Move up" for both?
- **F12** The hint's arrow nudges gently. Keep the movement, or still?
- **F13** Narrow controls show "Turn up" / "Turn down" only (the whole sentence would spill onto the next knob). OK?
- **F14** The words table above: approve, or mark changes.
- **F15** Unused ports are shown without the controller's name ("Port 2, Port 3", "User Port"). On Windows the names look different ("MIDIIN2 (MPK49)") and are shown whole. OK?
- **F16** On a mixer strip the number now hangs from the name block instead of the strip head (one line in `ctlMarkers`; still inside the same strip, c10 passes). OK?
- **F17** The Guide now says the MPK49's pads "aren't matched to the pads on screen yet: use Learn to place them". Right wording until your pad run (P1) fills the table?

## Noticed, not changed (rule 4)

- **c9b is timing-sensitive on this machine.** It failed once in seven runs during this work (one run of the controller tests, before the final commit: "seed 2: moved after the sweep ended", two late values instead of at most one) and passed the other six, including the full run. The part of the test that failed is the wobble after the knob has already picked up, where the hint is not on screen and `ctlHint` does nothing. The builder's report says the same seed needed tuning. I did not run it on the builder's commit to compare, so I can't say whether it was already this sensitive.
- The deliberate-move rule times each message when the page handles it, not when it arrived. Anything that holds the page up for a few milliseconds changes the gaps it measures. Not changed (behaviour).
- "MIDI: no device" on the MIDI button says "device" where everything new says "controller". It is the same string as on `main`. Not changed.
- "MIDI permission was not granted" (same as on `main`) says what happened but not what to do next.
- The Guide now says Safari has no MIDI in two places (the new line in Keys & MIDI and the older one two sections up).
- The "?" at the top of the MIDI menu stands alone above Undo and Redo (the builder noted why).
- In Dark, Storm, Reggae and Regal an unticked Full level box is white, as every other tick box is in those Looks (Ping-pong, Retrigger). Left to match them.
- A greyed Forget button has a grey fill in the light Looks and only a hairline in Garden: each Look's own greyed-button style.
- The tag is placed once, when the wait starts. If the mixer is scrolled sideways during the wait it stays where it was until it goes.
- Learn's chosen control keeps the builder's dashed outline. I did not restyle it.
- Open item C15b (tablet top bar) not touched.

## Not run, not looked at

- No real Push 2 or MPK49: the fake controllers in `tests/instrument.js` only.
- Chrome for Testing, headless, on this cloud machine only. No Firefox, Edge, Safari, real phone, tablet or touch screen.
- Phone (Garden, 390 × 844): the menu and the numbers were looked at and measured. The hint was measured there but not looked at.
- The hint was looked at on Daybreak and Synth in all ten Looks, on the Mixer in Garden only.
- At 1100 × 800 only Garden and Swiss were looked at; the other eight Looks were measured there, not looked at.
- Learn on, a controller switched off, and the light lit were looked at in Garden, Sky, Swiss, Dark and Reggae, not the other five.
- Three or more controllers at once (the list scrolling) was not tried.
- The hint on a learned control outside the eight was not tried; it uses the same code.
- No power or frame-rate measurement. The pass adds no canvas and no timer; the only running animations are the Learn lamp while Learn is on and the hint's arrow while a knob waits.
- No independent check.
- No USAGE.md row: the batch is not published.

## Files

- `index.html`: new `<style id="controllers-finish">` after the Returns finish; manager markup reordered (Learn and Panic first); `ctlHint` and its two calls; mixer number host; status-line, port and Guide words; two tooltips.
- `tests/run.py`: test c21.
- `tests/tools/controllers_shots.py`, `tests/tools/controllers_audit.py` (new): the pictures and the measurements above.
- `tests/reports/controllers/SPEC.md` (Visual finish section), this report, `RESULTS.md`, `finish/` (23 pictures).
- `reviews/spec-controller-automap/LOG.md`: F1 to F17 opened.

## Pictures (`tests/reports/controllers/finish/`)

- `midi-menu-garden-laptop.png`, `-studio-`, `-sky-`, `-neon-`, `-dark-`, `-storm-`, `-reggae-`, `-primary-`, `-swiss-`, `-regal-`: the open menu with both controllers, 1366 px.
- `midi-menu-garden-laptop-states.png`: Learn on, MPK49 switched off, both lights lit, keyboard focus on Panic.
- `midi-menu-garden-phone.png`: 390 × 844.
- `daybreak-numbers-garden.png`, `daybreak-numbers-swiss.png`, `daybreak-numbers-storm.png`: the whole Daybreak page with More open.
- `synth-numbers-garden.png`, `mixer-numbers-garden.png`.
- `pick-up-hint-garden-turn-up.png`, `pick-up-hint-garden-turn-down.png`, `pick-up-hint-sky-turn-up.png`, `pick-up-hint-sky-turn-down.png`: close-ups on Feedback and Echo level.
- `pick-up-hint-garden-synth.png`, `pick-up-hint-garden-mixer.png`: the short form.
