# EXP 0.3.43 Controllers — build spec (18 Dec 2026)

Approved by Justin 17 Dec 2026 (framework `reviews/spec-controller-automap/framework-v1.md`, log D1–D3). Numbers from his own run: `reviews/spec-controller-automap/T1-results.md`. Read both, and `CLAUDE.md`, before building.

Branch `controllers`. Never push to `main`. Commit and push at every milestone. This is the structure-and-engine build; a separate visual finish and an independent check follow.

## Spec changes received during the build (Justin, 18 Dec 2026, 00:37, relayed by the coordinator)

1. **MPK49 pads: fixed layout, not taught.** No Teach pads button or flow. The MPK49 profile holds a fixed pad table ({channel, note} → pad 1–16) as plain data at the top of the profile, marked "FILL FROM OWNER'S RUN". It ships **empty** until Justin's re-run gives the real notes; until then pad notes (any channel but 1) fall back to today's behaviour. Single pads can still be mapped with Learn (S5).
2. **Pick-up, not jump** (S2). After a knob or fader wakes, the on-screen control does not move until the controller's value reaches or crosses the on-screen value (or is within 3 of it); then it is followed value for value until it sleeps. A change on screen (mouse, touch, project load, another controller) while following asks for pick-up again. Nothing new is shown while waiting to pick up (a quiet hint is an open question for the visual finish). Relative encoders (Push) are unaffected.
3. **MPK49 fader 1 is missing on Justin's unit.** Faders 2–8 (controllers 13–19), left to right = Drum Bus, Sampler, Synth, Live Input, Daybreak Return, first effect return in mixer order, Master. Controller 12 (fader 1) unassigned. Buttons 2–8 (controllers 33–39) = mute toggles of those seven strips; button 1 (controller 32) unassigned. Unassigned controls stay learnable.
4. **Full level** switch confirmed as specified.

The sections below are updated to match.

## Hard limits

- **No change to sound.** The 12-variation same-sound test and the full suite must pass unchanged.
- No system-exclusive permission (`requestMIDIAccess` stays without sysex). Nothing is ever sent to a controller that has no profile with lights.
- With no controller connected, and before Enable MIDI is pressed, the machine behaves exactly as EXP 0.3.42.
- Phones: nothing new shown unless MIDI is enabled. Garden Look only on phones, as now.
- Rule 4: anything else you notice is reported, not fixed.
- Students appear only as codes. No browser `alert/confirm/prompt`.
- Version label everywhere: `EXP 0.3.43 Controllers` (one label, `SHMUNG_VERSION`, title, description, eyebrow, footer, `sw.js` cache name, `tests/run.py` VERSION).

## S1. MIDI manager (fixes audit defect G9)

- Every connected MIDI input is listed by name in the MIDI menu, each with: on/off, an activity light, a channel choice (All, 1–16), the profile name if recognised, Full level switch, and Forget.
- All switched-on inputs are listened to at once. Plug and unplug update the list without a reload and never swap which controller is in use. A controller that returns gets its saved settings back.
- New controllers default to on. Inputs of a recognised device that carry nothing useful are folded under the device (MPK49 Ports 2 and 3, Push 2 User Port): shown as one device, not five lines.
- The activity light ignores active sensing, clock and Push touch notes.
- **Panic** button: all notes off on Synth and Sampler, releases held pads, same effect as the existing Release all plus pad voices stopping per existing behaviour. Sends nothing to controllers except re-drawing lights.
- Settings (on/off, channel, full level, learned controls) are saved **on the device** (localStorage), keyed by controller name. Never in the project file. A project made with a controller opens identically without one.
- Incoming clock, start/stop/continue and system messages are ignored in this build.
- The existing Project → MIDI target (Drum pads, Sampler, Synth) keeps working for controllers with no profile and decides where **keys** go for profiled ones.

## S2. Slack and pick-up (all absolute knobs and faders, and Learn)

**Fix round 2 (18 Dec, after the independent check; replaces the timed asleep/awake rule, which was withdrawn: it stopped following after a rest of over about a second and never followed a slow turn, M1 and M2).** Every knob or fader has some slack, like the play in a gear. Turning it inside the slack changes nothing; turning it further drags the slack along. Each control keeps a window B wide over its 0–127 value: a value above the window drags it up, a value below drags it down, a value inside changes nothing. The value used (the "filtered" value) is the window's lower edge scaled so that 0 and 127 are both reachable: lower edge × 127 / (127 − B). Until a control has shown where its window sits, it moves nothing: it never acts on its first message, and every window that could still hold all its values so far is kept (builder's deviation from "window placed with the first value in its middle", so that a wobble narrower than B moves nothing and shows no hint wherever it starts; see BUILD-REPORT, fix round 2). Nothing depends on time: a rest of any length, and any speed of turn, give the same result. B is profile data, one number per control: MPK49 knobs (controllers 22–29) 8, because knob 4 wanders across about 7 values untouched; MPK49 faders (12–19) 3; every other absolute control, learned ones included, 3. **Pick-up** (Justin's decision, change 2) works on the filtered value: the on-screen control waits until the filtered value reaches or crosses it (or comes within 3 on the 0–127 scale), then follows every change for as long as nothing else moves it. Moving it another way (mouse, touch, project load, another controller) or the eight following a new page asks for pick-up again. The "turn up / turn down to pick up" hint shows only once the filtered value has changed without meeting the screen, and goes at pick-up, at a page change, and when the controller is switched off, unplugged or MIDI is turned off. Relative encoders (Push) and buttons have no slack. For Learn, see S5.

## S3. Profiles

Recognised by input name. Table-driven, one object per profile, so new profiles are data.

### Ableton Push 2 (name contains "Ableton Push 2"; use the **Live Port** for in and out, channel 1)

- Notes 0–12 are touch sensors: never sound, never light the activity light, never count for Learn.
- Grid: notes 36–99, rows of 8 from the bottom left. The profile holds a 64-entry table (grid position → pad slot). In this build the bottom-left 4×4 (notes 36–39, 44–47, 52–55, 60–63) is the 16 drum pads, **placed so each Push pad sits where its on-screen pad sits** (same row and column as the on-screen 4×4). The other 48 entries are empty: silent and dark. The table must be the only thing a later 64-pad build has to fill in.
- Pad lights (note-on, channel 1, velocity = colour index of the Push's default palette; no custom palette, that needs sysex): each of the 16 pads lit in the nearest default-palette colour to its on-screen pad colour, dimmer when the pad has no sound, bright white flash while it plays (from pad hits, sequencer and screen alike). The default palette is in Ableton's published interface document (github.com/Ableton/push-interface); read it, do not guess indices. Justin's run confirmed indices 122, 125, 126, 127 light.
- Buttons: Play (controller 85) = transport play/stop toggle as the top bar's Play; Record (86) = the machine's sequencer/pattern record if one exists, otherwise unassigned and reported; Metronome (9) = metronome on/off; Tap Tempo (3) = tap tempo if the machine has it, otherwise unassigned and reported. Button lights follow state (Play lit while playing, Metronome lit while on).
- Encoders 71–78: relative, two's-complement 7-bit (1–63 right, 127–65 left). They drive "the eight" (S4). Tempo encoder (14) = tempo ±1 BPM per click; Swing encoder (15) = swing if the machine has it, else unassigned; Master (79) = master level.
- Touch strip (pitch bend) = Synth pitch bend, as the app already does.
- User button (59): ignored.
- All lights off on: controller switched off, MIDI disabled, page hidden/unloaded. Redrawn on reconnect, project load, Look change and pad colour change. Throttle light messages so a busy pattern cannot flood the port.

### Akai MPK49 (name contains "MPK49"; Port 1)

- Keys: channel 1 notes → the MIDI target's keyboard instrument (existing behaviour).
- Pads: any note not on channel 1. **Fixed table (change 1)**: {channel, note} → pad 1–16, plain data at the top of the profile marked "FILL FROM OWNER'S RUN", shipped empty. Notes not in the table fall back to today's behaviour. Pad pressure (channel pressure not on channel 1) is ignored.
- Knobs: controllers 22–29 → "the eight" (S4), under the deliberate-move rule.
- Faders (change 3): controllers 13–19 → seven mixer levels, left to right: Drum Bus, Sampler, Synth, Live Input, Daybreak Return, the first effect return in mixer order, Master. Controller 12 (fader 1, dead on Justin's unit) unassigned and learnable.
- Buttons (change 3): controllers 33–39 → mute toggle of the same seven strips, one toggle per 127 received. Controller 32 unassigned and learnable.
- Transport: 115 rewind = back to the start of the pattern; 116 = unassigned; 117 = stop; 118 = play; 119 = same as the Push Record button.
- Clock from the MPK49 is ignored.

### Any other controller

Today's behaviour (MIDI target, existing note mapping), plus Full level, channel choice and Learn.

## S4. "The eight"

Eight on-screen controls per page that the eight encoders/knobs drive, following the page being shown (decision C3): Daybreak page and Pads page → Daybreak's eight main controls; Mixer → levels of eight strips (Drum Bus, Sampler, Synth, Live Input, Daybreak Return, the first two effect returns in mixer order, Master); Synth → the Synth's eight main controls; Sampling keyboard, Sequencer, Effects, Guide → Daybreak's eight. Choose the eight from the controls the page already presents as its main ones, left to right, and **list your choices in the build report as open questions**. While a profiled controller is switched on, each of the eight carries a small plain number marker 1–8 (structure only: a class and an element; the visual finish is a later step, keep it quiet and legible). No markers otherwise.

## S5. Learn

A Learn switch in the MIDI menu. While on: touch (or, from the keyboard, press Enter or Space on) any on-screen fader, knob, pad, mute, or transport button, the top bar's Play, Stop and Record included, then move/press a controller control. **Fix round 2:** a knob or fader counts only once its filtered value (S2) has travelled 10 since Learn was waiting on that control; onto a pad, mute or transport button only something that behaves like a button counts (64 or more after a value under 32, or a first-ever 127), so a knob resting near the top never becomes a button. **Follow-up (18 Dec, agreed):** a control whose every message since it was first seen has carried the same single value of 64 or more also counts, because an MPK49 button only ever sends 127 and could otherwise not be learned once it had been pressed; a control that has sent two different values never counts this way. Escape ends Learn, and so does turning MIDI off; while Learn is on the page root carries `data-midi-learn="on"` and the top bar's MIDI & Keys button reads "Learn on" (the sign, see Visual finish: follow-up) → mapped, a short confirmation, saved on the device for that controller. A learned mapping overrides the profile for that control. Forget (per controller) clears learned controls. Learn off on page change is not required; Learn must never fire from touch notes, active sensing, clock, or a sleeping knob.

## S6. Guide

Update the "Keys & MIDI" Guide entry in plain student-and-musician language: Enable MIDI, the controller list, Push 2 and MPK49 out of the box, Teach pads, Learn, Panic, and that Safari has no MIDI for web pages. Keep the Guide's existing voice. Do not reword anything else.

## Tests (add to `tests/run.py`, fakes in `tests/instrument.js`)

Fake controllers named exactly like the real ones (MPK49 Port 1–3 in, Port 1–2 out; Push 2 Live and User in and out), with active sensing on both Push ports and clock on MPK49 Port 1.

c1 first-device bug gone: MPK49 listed first, a Push pad still plays its pad · c2 two controllers at once · c3 unplug/replug keeps settings and never swaps · c4 channel choice filters · c5 Push touch notes 0–12 sound nothing and don't light activity · c6 Push 4×4 → right pads, matching screen positions; other 48 silent and never lit · c7 lights: only to Push Live Port, correct on load, flash on play, all off on disable and on pagehide, nothing ever sent to MPK49 or an unprofiled output · c8 Push buttons and tempo/master encoders, relative decoding both directions · c9a–c9f (fix round 2, time-independent, every message checked against a model of S2): c9a a 76–83 wobble (6 × 2000 messages, fresh filter each) moves nothing, never shows the hint, is never learned, and a 121–127 wobble is never learned onto a pad · c9b knob and screen in agreement, rests of 0.3, 1.3, 2 and 5 s, then turns both ways followed; fader 2 fades to the bottom after a 2 s rest · c9c steady turns at 15, 60, 100 and 200 ms a value followed · c9d both ends reachable, slack and slack + 1, a single 0→127 jump · c9e 30 seeded sweep-then-wobble runs: nothing moves after the stop, pulls to 0 end at the minimum · c9f pick-up both ways, again after an on-screen change, hint clearing · c7b Push lights off while the tab is hidden · c22 Learn fixes · c23 On/Off keeps focus, a Channel change releases held notes · c24 Learn sign on the top bar · c25 an MPK49 button pressed before Learn is still learned · c10 MPK49 knobs follow the page (S4), with pick-up · c11 faders 13–19 and mute buttons 33–39 (seven strips, 12 and 32 unassigned), with pick-up · c12 transport 115–119 · c13 MPK49 fixed pad table: a filled table (made-up numbers injected by the test) plays the right pads; the shipped empty table falls back to today's behaviour · c14 Learn: map, override, saved, Forget · c15 Full level · c16 Panic · c17 nothing saved in the project file; project round-trip identical with and without a controller · c18 no controller / MIDI not enabled: DOM and behaviour as before (no markers, no new visible controls outside the MIDI menu) · c19 Guide entry present · c20 no-MIDI browser (Safari stand-in): said plainly, nothing breaks.

Then the full suite (all existing tests, including the 12-variation same-sound test) with `REPORT_BATCH=controllers`. Report pass counts and the commit they ran on.

## Visual finish (18 Dec 2026, built on top of 41bb37c; report `FINISH-REPORT.md`, pictures `finish/`)

Display and wording only. Nothing here changes a sound, a MIDI message, when or how a value is applied, or what is saved. Every design choice is an open question for Justin (F1 onwards in `FINISH-REPORT.md`).

- **MIDI manager.** Learn and Panic are the first row (Panic keeps its place however many controllers are listed), then the note, then the controllers ruled off with hairlines, then Turn MIDI off. Each controller: activity light, name, On/Off switch, one status line, the unused ports, then Channel, Full level and Forget in one row. Everything pressed is 44 px tall; no text under 12 px; text contrast at least 4.5:1 and a visible keyboard focus ring in all ten Looks (measured by `tests/tools/controllers_audit.py`).
- **Index numbers 1–8** (`.ctl-eight-mark`): 12 px, the Look's own type and muted colour. On the control's label line at the right (Time, Feedback, Echo level, Character, mixer strip names); just left of the knob where the control is a small knob (HPF, LPF, Width, the Synth's eight); hanging left of the label on Return level. Phone layout has its own three positions. Which controls are marked, and their numbers, are unchanged.
- **Pick-up hint (B12 answered by building it; S2).** While a woken knob or fader waits to pick up, a small tag sits under the on-screen control: "Turn up to pick up" or "Turn down to pick up" (on a narrow control the tag shows "Turn up" / "Turn down" and keeps the whole sentence for screen readers). It floats over the page, so nothing moves, and goes the moment the control is picked up or the knob falls asleep. It only reads the waiting state (`ctlHint`, called from `ctlAbsolute` and `ctlSleep`).
- **Words.** Menu status lines and four Guide sentences reworded; full before-and-after table in `FINISH-REPORT.md`.
- **Test c21** pick-up hint: appears while waiting with the right direction and words, under its control, outside the layout; gone at pick-up; gone when the knob sleeps; fits a mixer strip; none left after Turn MIDI off.

### Follow-up after the independent check (18 Dec 2026; report: the last section of `FINISH-REPORT.md`)

Placement, display and words only, plus the one agreed Learn rule above (S5). `ctlHint`'s state logic is unchanged.

- **Where the pick-up hint sits (check finding S5).** It must leave the control's name, value readout and 1–8 number readable, keep off its other knobs and buttons, and stay inside its panel. In order: the tag under the control (under a long slider, at the nearest clear place to its middle); the tag above it; where neither is clear, the arrow alone in a small ring, at a knob's right shoulder (Synth knobs) or beside the value readout (mixer strips, left of the dB figure). The whole sentence stays for screen readers. Each place is tried first keeping off neighbouring controls' words and knobs too, then keeping off the control's own only. A control scrolled out of its panel shows no hint until it is scrolled back; a waiting hint is placed again when anything scrolls or the window changes size.
- **A sign that Learn is on (check finding S4).** While the root has `data-midi-learn="on"`, the top bar's MIDI & Keys button is filled in the Look's ink colour and reads "Learn on" with a small lamp ("Learn" on the phone). The words are swapped inside the button's own box, so the bar and the button keep their size. With the menu closed, one press (or Enter) on it ends Learn and does not open the menu; with the menu open a press closes the menu and Learn stays on. Accessible name: "Learn is on. Press here or press Escape to end Learn." Tooltip: "Learn is on: what you touch is chosen, not played. Press here or press Escape to end Learn." In Daybreak Focus (which hides this menu) the button shows as the sign from 900 px wide; narrower than that there is no room in the bar and no sign (open question F20). Pads still do not play by mouse while Learn is on (unchanged).
- **Words.** Guide "Keys & MIDI": the knobs-and-faders sentence (slack, pick-up, tag or arrow) and the Learn sentence (Play, Stop and Record; the sign; Escape). The Learn-on notice says a touched control won't play and that Escape ends Learn. Table in the report.
- **Tests.** c21 extended: the hint's box does not touch the value readout or the name on Feedback, on Synth Cutoff and on the Synth mixer strip. **c24** Learn sign: absent when Learn is off, present on all eight pages when on, a press ends Learn, top bar and button the same size. **c25** an MPK49 button pressed once outside Learn is still learned; knobs wobbling 125–127 and 90–91 are not.
- **Measured by** `tests/tools/controllers_followup_audit.py` (hints: every one of the eight on Daybreak, Synth and Mixer, each scrolled into view, against every word, knob, button and field of the page; bar: top bar and button with Learn off and on); pictures by `tests/tools/controllers_followup_shots.py`.

## Hand-over

`tests/reports/controllers/BUILD-REPORT.md`: what was built, item-by-item check against S1–S6 and c1–c20 (self-check, labelled as such), every builder's choice as a numbered open question, anything noticed and not changed, what was not run. Model and agent named.
