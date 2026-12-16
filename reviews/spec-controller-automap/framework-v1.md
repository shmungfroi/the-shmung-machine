# Controller auto-map — framework v1 (17 Dec 2026)

Status: **APPROVED 17 Dec 2026** (C1, C3–C8 as recommended; C2 changed, see the log D1–D2). T1 probe add-on built on `audio-midi`; the Controllers build waits for Justin's T1 report. Asked by Justin 17 Dec 2026: once Returns is done, "the app to be auto-mapped by controllers like his MPK49 and Push 2".

## Aim

Plug in a controller, press Enable MIDI once, and it plays the machine straight away with a sensible layout: no menus, no assigning. Anything the ready-made layout doesn't cover can be taught in two moves (touch a control on screen, move a control on the controller).

## What the machine does today (evidence)

- Takes the **first** MIDI input only, and swaps to whatever is first after any plug or unplug (defect G9, Audio & MIDI audit). With the MPK49 and Push 2 both connected it listens to "Akai MPK49 Port 1" and never hears the Push.
- One target at a time (Project → MIDI target: Drum pads, Sampler or Synth). No channel filter, no panic, no Learn, nothing sent back to the controller (no pad lights).
- Probe, Chrome, 16 Dec: MPK49 shows as three inputs and plays on channels 1 and 2 with aftertouch; Push 2 shows as Live Port (pads, encoders, touch strip all arrive, channel 1) and User Port (active sensing only). Both send to a web page without any driver.

## Scope

1. **MIDI manager** (this is Release D of the Audio & MIDI commission, brought forward): every connected controller listed by name, each switched on or off, several at once, an activity light that ignores the Push's constant "I'm alive" signal, a channel choice, a Panic button, and the choice remembered on the device.
2. **Profiles**: the machine recognises a controller by its name and applies a ready-made layout.
   - **Ableton Push 2**: a 4×4 block of the grid is the 16 pads in MPC order, lit in each pad's colour and flashing when it plays; Play, Record, Metronome and Tap Tempo buttons drive the transport; the eight encoders drive the page you're on; the touch strip stays pitch bend for the Synth. Lighting the pads means the machine sends MIDI back to the Push; whether that works while Live is closed is the first thing the probe checks (see T1).
   - **Akai MPK49**: keys play the Synth or Sampler, the 12 pads play drum pads 1–12 (pad bank B reaches 13–16), eight faders are mixer levels, eight knobs are the page you're on, transport buttons drive the transport. The MPK49 can't tell a page which preset it is on, and its pads and transport change with the preset, so the profile is written for one named preset and the Guide says which. Its transport buttons default to a message type (MMC) that Chrome only passes on with an extra permission; switching the MPK's transport to its MIDI or CTRL mode avoids that.
   - **Any other controller**: keys and pads work by the General MIDI drum notes as now, plus Learn.
3. **Learn**: a Learn switch; touch any fader, knob or pad on screen, move a control, done. Saved on the device per controller, with Forget.
4. **Guide** entry and a one-page controller sheet for each profile.

Not in this build: the Push 2's screen (a different connection from MIDI, its own job), MIDI clock in and out (belongs with the plug-in/DAW work), Sub 37 profile (add on request), any change to sound.

## Decisions needed

| id | question | recommendation |
|---|---|---|
| C1 | Bring Release D forward and build this next, ahead of Release B (Input), which is waiting on your Firefox and Safari probe runs? | Yes |
| C2 | Push 2 grid. **Decided 17 Dec:** the profile addresses the whole 8×8 grid from the start ("64-ready"); until the 64-pad option exists, one quarter (bottom-left 4×4) is the 16 pads and the other three quarters stay dark. Sequencer steps and notes on the grid are not in this build. | decided |
| C3 | Encoders and knobs follow the page you're on (Daybreak's main controls on Daybreak, levels on the Mixer), or stay fixed on Daybreak always? | Follow the page, Daybreak when on Pads |
| C4 | MPK49: write the profile for one factory preset and have you load it, or ask Chrome for the extra permission so the machine can also read MMC transport? | One preset, transport set to MIDI/CTRL; no extra permission |
| C5 | Two controllers at once (MPK49 keys and Push pads together)? | Yes |
| C6 | Mappings saved on the device (follow you, not the project), so a student's project opens fine with no controller? | Yes |
| C7 | Name: EXP 0.3.43 Controllers, and Release B becomes EXP 0.3.44 Input? | Yes |
| C8 | Sub 37 profile in this build? | No, later |

## Test plan

- T1 (before the build, 5 minutes, on your Mac): add a "light test" to the probe page on `audio-midi`: it tries to light a Push 2 pad and reads back your MPK49's pads, knobs, faders and transport on the preset you choose. This fixes the real numbers the profiles are built on.
- Automated: fake controllers in the test suite (named like the real ones, three ports, two channels, active sensing); first-device bug gone; two at once; channel filter; Panic; Learn and Forget; lights sent only to the right port; nothing sent to a controller without a profile; full suite and the 12-variation same-sound test.
- Physical (your checklist): Push 2 and MPK49, alone and together, unplug and replug mid-song, Chrome. Firefox as a second browser. Safari on Mac has no Web MIDI, to be stated in the Guide.
- One independent check of the merged build, then your preview and "push".

Routing: Opus for the MIDI manager and profiles, Fable for the look and the independent check.

📏 Size: L — like "0.3.42 Returns" (~40 chat steps delegating, 4 full test runs, one Opus build ~270k, one Fable finish ~245k, one Fable check ~320k). Best in this fresh chat or its own.
