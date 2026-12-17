# EXP 0.3.43 Controllers — build spec (18 Dec 2026)

Approved by Justin 17 Dec 2026 (framework `reviews/spec-controller-automap/framework-v1.md`, log D1–D3). Numbers from his own run: `reviews/spec-controller-automap/T1-results.md`. Read both, and `CLAUDE.md`, before building.

Branch `controllers`. Never push to `main`. Commit and push at every milestone. This is the structure-and-engine build; a separate visual finish and an independent check follow.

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
- Settings (on/off, channel, full level, taught pads, learned controls) are saved **on the device** (localStorage), keyed by controller name. Never in the project file. A project made with a controller opens identically without one.
- Incoming clock, start/stop/continue and system messages are ignored in this build.
- The existing Project → MIDI target (Drum pads, Sampler, Synth) keeps working for controllers with no profile and decides where **keys** go for profiled ones.

## S2. Deliberate-move rule (all absolute knobs and faders, and Learn)

A controller knob or fader is asleep until its value moves at least 8 away from where it was resting, inside 400 ms. Once awake it is followed value for value. It falls asleep again after 1.2 s without moving more than 3. On waking the on-screen control jumps to the knob's value (no pickup in this build). Relative encoders (Push) and buttons are exempt. Evidence: MPK49 controller 25 wanders across 76–83 untouched.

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
- Pads: any note not on channel 1. **Taught once**: a "Teach pads" button asks "Hit pad 1 … pad 16" in turn (Skip and Done available; works for 12 pads plus bank B), stores note+channel → pad slot on the device. Until taught, these notes fall back to today's behaviour. Pad pressure (channel pressure not on channel 1) is ignored.
- Knobs: controllers 22–29 → "the eight" (S4), under the deliberate-move rule.
- Faders: controllers 12–19 → eight mixer levels, left to right: Drum Bus, Sampler, Synth, Live Input, Daybreak Return, the first two effect returns in mixer order, Master. (12 was not seen in the run; mapped by sequence and flagged.) If one of these strips does not exist under that name, use the nearest and report it.
- Buttons: controllers 32–39 → mute toggle of the same eight strips, one toggle per 127 received.
- Transport: 115 rewind = back to the start of the pattern; 116 = unassigned; 117 = stop; 118 = play; 119 = same as the Push Record button.
- Clock from the MPK49 is ignored.

### Any other controller

Today's behaviour (MIDI target, existing note mapping), plus Full level, channel choice and Learn.

## S4. "The eight"

Eight on-screen controls per page that the eight encoders/knobs drive, following the page being shown (decision C3): Daybreak page and Pads page → Daybreak's eight main controls; Mixer → levels of the eight strips named above; Synth → the Synth's eight main controls; Sampling keyboard, Sequencer, Effects, Guide → Daybreak's eight. Choose the eight from the controls the page already presents as its main ones, left to right, and **list your choices in the build report as open questions**. While a profiled controller is switched on, each of the eight carries a small plain number marker 1–8 (structure only: a class and an element; the visual finish is a later step, keep it quiet and legible). No markers otherwise.

## S5. Learn

A Learn switch in the MIDI menu. While on: touch any on-screen fader, knob, pad, mute, or transport button, then move/press a controller control (deliberate-move rule applies) → mapped, a short confirmation, saved on the device for that controller. A learned mapping overrides the profile for that control. Forget (per controller) clears taught pads and learned controls. Learn off on page change is not required; Learn must never fire from touch notes, active sensing, clock, or a sleeping knob.

## S6. Guide

Update the "Keys & MIDI" Guide entry in plain student-and-musician language: Enable MIDI, the controller list, Push 2 and MPK49 out of the box, Teach pads, Learn, Panic, and that Safari has no MIDI for web pages. Keep the Guide's existing voice. Do not reword anything else.

## Tests (add to `tests/run.py`, fakes in `tests/instrument.js`)

Fake controllers named exactly like the real ones (MPK49 Port 1–3 in, Port 1–2 out; Push 2 Live and User in and out), with active sensing on both Push ports and clock on MPK49 Port 1.

c1 first-device bug gone: MPK49 listed first, a Push pad still plays its pad · c2 two controllers at once · c3 unplug/replug keeps settings and never swaps · c4 channel choice filters · c5 Push touch notes 0–12 sound nothing and don't light activity · c6 Push 4×4 → right pads, matching screen positions; other 48 silent and never lit · c7 lights: only to Push Live Port, correct on load, flash on play, all off on disable and on pagehide, nothing ever sent to MPK49 or an unprofiled output · c8 Push buttons and tempo/master encoders, relative decoding both directions · c9 deliberate-move rule: a wandering controller 25 (76–83, forever) moves nothing and cannot be learned; a real sweep is followed · c10 MPK49 knobs follow the page (S4) · c11 faders and mute buttons · c12 transport 115–119 · c13 Teach pads incl. Skip, saved on device, survives reload; Forget clears · c14 Learn: map, override, saved, Forget · c15 Full level · c16 Panic · c17 nothing saved in the project file; project round-trip identical with and without a controller · c18 no controller / MIDI not enabled: DOM and behaviour as before (no markers, no new visible controls outside the MIDI menu) · c19 Guide entry present · c20 no-MIDI browser (Safari stand-in): said plainly, nothing breaks.

Then the full suite (all existing tests, including the 12-variation same-sound test) with `REPORT_BATCH=controllers`. Report pass counts and the commit they ran on.

## Hand-over

`tests/reports/controllers/BUILD-REPORT.md`: what was built, item-by-item check against S1–S6 and c1–c20 (self-check, labelled as such), every builder's choice as a numbered open question, anything noticed and not changed, what was not run. Model and agent named.
