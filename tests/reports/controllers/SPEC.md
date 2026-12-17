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

## S2. Deliberate-move rule (all absolute knobs and faders, and Learn)

A controller knob or fader is asleep until its value moves at least 8 away from where it was resting, inside 400 ms. **Staying awake (follow-up to B11, 18 Dec):** once awake, a value is followed only if it carries on in the direction of the move, further than the move has gone so far. The first value that doesn't (a repeat or a step back) means the hand has stopped: nothing the control sends moves the screen any more, and it falls asleep 0.9 s later (1.2 s at most after the move last went further). While it is stopped, only a move of 8 or more from where it stopped is followed again, so a deliberate turn back still works and a wobble within 8 of the resting point never moves anything or wakes it. If a move suddenly slows to less than half its pace (a fast turn ending in a wobble), the slower values are followed only from the third one in a row that keeps going the same way. A slow, steady turn is followed value for value. Learn uses the same rule. **Pick-up (change 2):** once awake, the on-screen control does not move until the controller's value reaches or crosses the on-screen value (or is within 3 of it); from then on it is followed value for value. If the on-screen value changes another way while following, pick-up is needed again. Relative encoders (Push) and buttons are exempt. Evidence: MPK49 controller 25 wanders across 76–83 untouched.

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

A Learn switch in the MIDI menu. While on: touch any on-screen fader, knob, pad, mute, or transport button, then move/press a controller control (deliberate-move rule applies) → mapped, a short confirmation, saved on the device for that controller. A learned mapping overrides the profile for that control. Forget (per controller) clears learned controls. Learn off on page change is not required; Learn must never fire from touch notes, active sensing, clock, or a sleeping knob.

## S6. Guide

Update the "Keys & MIDI" Guide entry in plain student-and-musician language: Enable MIDI, the controller list, Push 2 and MPK49 out of the box, Teach pads, Learn, Panic, and that Safari has no MIDI for web pages. Keep the Guide's existing voice. Do not reword anything else.

## Tests (add to `tests/run.py`, fakes in `tests/instrument.js`)

Fake controllers named exactly like the real ones (MPK49 Port 1–3 in, Port 1–2 out; Push 2 Live and User in and out), with active sensing on both Push ports and clock on MPK49 Port 1.

c1 first-device bug gone: MPK49 listed first, a Push pad still plays its pad · c2 two controllers at once · c3 unplug/replug keeps settings and never swaps · c4 channel choice filters · c5 Push touch notes 0–12 sound nothing and don't light activity · c6 Push 4×4 → right pads, matching screen positions; other 48 silent and never lit · c7 lights: only to Push Live Port, correct on load, flash on play, all off on disable and on pagehide, nothing ever sent to MPK49 or an unprofiled output · c8 Push buttons and tempo/master encoders, relative decoding both directions · c9b after a real sweep, a wobble within 8 of where it stopped moves nothing (at most one final value within 300 ms) and the control is asleep within 1.2 s · c9c a slow turn (10 values a second for 3 s) is followed smoothly, from asleep and while awake · c7b Push lights off while the tab is hidden, redrawn when shown · c9 deliberate-move rule and pick-up: a wandering controller 25 (76–83, forever) moves nothing and cannot be learned; no jump on wake; a real sweep is followed after it crosses the on-screen value; pick-up needed again after an on-screen change · c10 MPK49 knobs follow the page (S4), with pick-up · c11 faders 13–19 and mute buttons 33–39 (seven strips, 12 and 32 unassigned), with pick-up · c12 transport 115–119 · c13 MPK49 fixed pad table: a filled table (made-up numbers injected by the test) plays the right pads; the shipped empty table falls back to today's behaviour · c14 Learn: map, override, saved, Forget · c15 Full level · c16 Panic · c17 nothing saved in the project file; project round-trip identical with and without a controller · c18 no controller / MIDI not enabled: DOM and behaviour as before (no markers, no new visible controls outside the MIDI menu) · c19 Guide entry present · c20 no-MIDI browser (Safari stand-in): said plainly, nothing breaks.

Then the full suite (all existing tests, including the 12-variation same-sound test) with `REPORT_BATCH=controllers`. Report pass counts and the commit they ran on.

## Visual finish (18 Dec 2026, built on top of 41bb37c; report `FINISH-REPORT.md`, pictures `finish/`)

Display and wording only. Nothing here changes a sound, a MIDI message, when or how a value is applied, or what is saved. Every design choice is an open question for Justin (F1 onwards in `FINISH-REPORT.md`).

- **MIDI manager.** Learn and Panic are the first row (Panic keeps its place however many controllers are listed), then the note, then the controllers ruled off with hairlines, then Turn MIDI off. Each controller: activity light, name, On/Off switch, one status line, the unused ports, then Channel, Full level and Forget in one row. Everything pressed is 44 px tall; no text under 12 px; text contrast at least 4.5:1 and a visible keyboard focus ring in all ten Looks (measured by `tests/tools/controllers_audit.py`).
- **Index numbers 1–8** (`.ctl-eight-mark`): 12 px, the Look's own type and muted colour. On the control's label line at the right (Time, Feedback, Echo level, Character, mixer strip names); just left of the knob where the control is a small knob (HPF, LPF, Width, the Synth's eight); hanging left of the label on Return level. Phone layout has its own three positions. Which controls are marked, and their numbers, are unchanged.
- **Pick-up hint (B12 answered by building it; S2).** While a woken knob or fader waits to pick up, a small tag sits under the on-screen control: "Turn up to pick up" or "Turn down to pick up" (on a narrow control the tag shows "Turn up" / "Turn down" and keeps the whole sentence for screen readers). It floats over the page, so nothing moves, and goes the moment the control is picked up or the knob falls asleep. It only reads the waiting state (`ctlHint`, called from `ctlAbsolute` and `ctlSleep`).
- **Words.** Menu status lines and four Guide sentences reworded; full before-and-after table in `FINISH-REPORT.md`.
- **Test c21** pick-up hint: appears while waiting with the right direction and words, under its control, outside the layout; gone at pick-up; gone when the knob sleeps; fits a mixer strip; none left after Turn MIDI off.

## Hand-over

`tests/reports/controllers/BUILD-REPORT.md`: what was built, item-by-item check against S1–S6 and c1–c20 (self-check, labelled as such), every builder's choice as a numbered open question, anything noticed and not changed, what was not run. Model and agent named.
