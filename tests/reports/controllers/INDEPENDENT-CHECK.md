# EXP 0.3.43 Controllers — independent check

18 Dec 2026. Branch `controllers` at `95e3195` (code commit `b470a16`), compared with `origin/main` (`6a36592`, EXP 0.3.42 Returns).

**Independent check** by one Fable agent (Fable 5.2, `claude-fable-5-2`) that built none of this. No other model or agent was used. No app code was changed and nothing was fixed. Probes, their printed results and pictures are in `tests/reports/controllers/check/`. The builders' reports were read only after my own findings were formed.

## Verdict: NOT READY

The sound is unchanged, the page is untouched when no controller is used, the Push 2 and MPK49 layouts do what the spec lists, and the lights are safe. But the knobs and faders fail the most ordinary use: **turn a knob, rest your hand for more than about a second, turn it again, and nothing happens** (M1). A slow turn does nothing at all (M2). Both are in the engine's deliberate-move and pick-up rules, not in the look.

## Findings

"New" = new in this build. "On main" = already in EXP 0.3.42.

### Must

| id | Finding and evidence | Spec item or rule | New? |
|---|---|---|---|
| M1 | **After a rest, a knob or fader that agrees with the screen is not followed.** Knob 2 picked up Feedback and followed it to 80. After a rest of 1.3 s, 2 s or 5 s, a plain turn of 40 values (10 ms a value) down or up moved nothing: screen stayed at 80, knob ended at 40 or 120. The tag told the player to turn the **opposite** way ("Turn up to pick up" while turning down). With rests of 0.3, 0.7 and 1.0 s the same turn was followed. Same on a fader: MPK49 fader 2 followed Drum Bus to -3.5 dB; after 2 s a full fade to the bottom left it at -3.5 dB. Fader and screen both at the bottom, fader pushed up: nothing, tag says "Turn down". Cause: the control wakes only after moving 8, by which time it is 8 away from the screen value and moving away, so it never "reaches or crosses" it. The only way back is to turn past the old value and return without pausing. Probes `probe_knobs.py K10` (12 cases, 6 failed: every rest over 1.2 s), `probe_rest_fader.py`. | S2 (pick-up must not stop a control that already agrees with the screen); S3 "Knobs → the eight", "Faders → seven mixer levels" | New |
| M2 | **A steady turn slower than about 20 values a second is never followed.** From asleep, one steady turn from 40 to 89 across the on-screen value: followed at 15, 30 and 45 ms a value; **never followed** at 60, 100 and 200 ms a value (screen stayed at 49.5, knob went to 89). 60 ms a value is a full sweep in 7.6 s, so any slow filter sweep or slow fade is ignored from start to finish. Test c9c claims "a slow turn (10 values a second for 3 s) is followed smoothly, from asleep"; it only passes because it first sends ten values 12 ms apart to wake the knob. The build report does list this as a limit. `probe_knobs.py K3`, and K2 (all six sweeps at 70 ms a value never moved the screen: 30.5 values out). | SPEC Tests, c9c ("from asleep"); S2 "A slow, steady turn is followed value for value" | New |

### Should

| id | Finding and evidence | Spec item or rule | New? |
|---|---|---|---|
| S1 | **Short moves near either end, and a move of exactly 8 from rest, are not followed.** Fader resting at 6, pulled shut (5,4,3,2,1,0): screen stays at 6.4. Knob at 121 turned to full (127): screen stays at 120.7. Rests at 60, moved quickly to 68 (62,64,66,68): not followed, though that is 8 from where it rested (the app measures from the first message it sees, not from the resting value). A single message jumping 0 to 127: not followed. `probe_knobs.py K4`. So a fader within 7 of the bottom cannot be closed without first pushing it up. | S2 "moves at least 8 away from where it was resting" | New |
| S2 | **A move that slows to a stop can end 1 to 3 values short, and the first wobble values after a stop can still move the screen.** Fast pull to zero slowing at the end: screen ends at 2.5, knob at 0 (on a mixer fader about 1.4 dB above the bottom). Push to full: 124.5 of 127. In 30 sweep-then-wobble runs at five hand speeds, 4 runs (apart from the M2 cases) broke the builders' own rule "ends on the knob's value, at most one later change inside 300 ms": up to two later changes, the last at 307 ms, drift up to 2.6 values; one sweep ended 2.6 values short and stayed there. No sustained drift was seen in any run. `probe_knobs.py K2, K4`. This is also why c9b is unreliable (see below). | S2; test c9b | New |
| S3 | **Learn can take an untouched knob as a button.** With Learn waiting on a pad (or a mute, Play, Stop), any controller value of 127 counts as a press. A knob resting at the top of its travel and wobbling 121 to 127 was learned onto pad 06 without being touched. `probe_knobs.py K9b`. (With a fader or knob as the target, 15 s of the recorded 76 to 83 wobble was not learned: that part holds.) | S5 "Learn must never fire from … a sleeping knob" | New |
| S4 | **Learn stays on with nothing on the page to say so, and while it is on the pads and faders don't work by mouse.** After a mapping, Learn stays on. With the menu closed the only sign is a short notice after you press something. A pad pressed then does not sound; it becomes the next Learn target (picture `check/shots/G4-learn-on-menu-closed.png`). Escape does not end it. Also: the Guide says "touch a … transport button on screen", but the Play, Stop and Record buttons in the top bar (the ones always on screen) cannot be chosen; only the Sequencer page's own Play and Stop, the Live record button and the Metronome button can. `probe_manager.py G4`. The build report lists "Learn stays on" as B8 but not the dead pads or the top bar. | S5; S6 (Guide accuracy); rule 7 | New |
| S5 | **The pick-up tag covers the value it is asking you to reach.** On every mixer strip the tag sits on the dB readout ("-40.0 dB", "6.0 dB" hidden); on every Synth knob it sits on the value ("8.0 kHz" hidden). All ten Looks at 1366 px, five at 1100 px, and the phone, where it also crowds the Mute button. Measured (`look-1366-output.txt`) and looked at (`shots/L-mixer-garden.png`, `sheet-L-mixer-2.png`, `sheet-L-synth-mixer-crops.png`, `sheet-P-phone.png`). The finish report raises it as question F10. | Check 8 "nothing overlapping"; rule 6 | New |
| S6 | **On the Daybreak page, five of the eight are out of sight when the page opens.** Numbers 1 to 3 show (Time, Feedback, Echo level). 5 to 8 are inside the folded "More" panel and 4 (Character) is below the first screen. Knobs 5 to 8 change controls nobody can see, and no pick-up tag appears for a hidden control. Picture `shots/marks-focus-default-garden.png`. The build report (B16) says where the eight come from but not that they start hidden. On Pads and Sequencer pages no number shows at all (the eight are Daybreak's, on another page). | S4 "the controls the page already presents as its main ones" | New |
| S7 | **Keyboard-only use: focus is thrown out of the menu after On/Off, and Learn cannot be used without a mouse or finger.** Pressing a controller's On/Off switch with Enter rebuilds the list and focus lands on the page body. A Learn target can only be chosen by a pointer press. Everything else works by keyboard and shows a 2 px ring. `probe_a11y.py`. | Check 8 "keyboard-only use" | New |
| S8 | **Top bar taller than `main` in Full Machine at tablet widths (open item C15b, wider in this build).** Measured every 3 px from 700 to 1000 px against `main`: Garden is 11.9 px taller at 784–793, 808–826 and 919–949 px; Sky, Swiss, Regal and Studio are 11.5 to 11.9 px taller at 802–811, 826–844 and 955–982 px. Daybreak Focus: same as `main` at every width tested. `probe_untouched.py U3`. | Hard limit "as EXP 0.3.42" (known open item) | New at these widths |

### Could

| id | Finding and evidence | New? |
|---|---|---|
| C1 | The pick-up tag is left floating over the wrong page for up to 1.2 s when the page is changed mid-wait ("Turn up to pick up" over the Mixer's return strips, belonging to Feedback). `shots/K7-hint-left-after-page-change.png`. The finish report says the tag goes "the moment" it should; not on a page change. | New |
| C2 | Changing a controller's Channel while a key is held leaves that note sounding until Panic. | New |
| C3 | The same note held on two controllers: releasing it on one stops it for both. | New (two controllers are new) |
| C4 | No margin on the wobble: the recorded wobble is 7 wide, the threshold is 8. A wobble 12 wide (74–85) while asleep woke the knob (tag shown) but moved nothing in 20 s; 76–84 moved nothing. Fine today, thin if the knob gets worse. `probe_knobs.py K1f, K1g`. | New |
| C5 | Words. "MIDI: 0 controllers" when the only controller left is switched off. The MIDI button says "MIDI: Ableton Push 2 Live Port" while the list says "Ableton Push 2". "MIDI: no device" beside "controller" everywhere else (on main). The status lines wrap leaving one word alone ("… · 2 / learned", "… Project / & tools") in every Look. Guide: "lit in their colours" overstates (only red, green, blue and grey are possible; build report B1). Guide says nothing about slow turns being ignored. | New |
| C6 | Screen readers: the three switches are all named just "On" or "Off", the three tick boxes all "Full level", and the list items have no name, so only Channel says which controller it belongs to. Notices and the tag are announced; numbers 1–8 are hidden from screen readers. | New |
| C7 | On the Mixer the numbers read 8, 1, 2 … 7 from left to right (Master is leftmost; build report B18), and the MPK49's fader numbers are one more than the number on the strip they move (fader 2 moves the strip marked 1). | New |
| C8 | Number 7 on the Synth (Filter envelope) sits level with the label's second line; 1 to 6 and 8 sit beside the knob. | New |
| C9 | An unticked Full level box is bright white in the dark Looks other than Garden (as other tick boxes there are). | Pattern on main |
| C10 | In Daybreak Focus (how the app opens) the top bar has no MIDI & Keys menu, so Panic, Learn and Turn MIDI off cannot be reached there once MIDI is on. | Menu hidden on main; Panic is new |

## What held (with numbers)

**1. Same sound (my own probe, `probe_same_sound.py`; not r10).** A different project from r10's: six pads, a Sampler line (pad 04 copied to the Sampler), a Synth line, swing, tempo 97, five effects, pans and thirteen sends. Built by the same clicks in `main` and in this build, MIDI never enabled, exported with each app's own Export button, twice each, compared sample by sample.

| Case | Samples | Largest difference main vs this build | main vs itself |
|---|---|---|---|
| A built by the same clicks in each build | 301,199 | 2.68e-7 | 2.68e-7 |
| B same, Daybreak delay running | 327,341 | 2.53e-7 | 2.68e-7 |
| C file saved by main, opened in both | 301,199 | 2.68e-7 | 2.68e-7 |
| D file saved by this build, opened in both | 301,199 | 2.68e-7 | 2.68e-7 |
| E file saved by main, Daybreak running | 327,341 | 2.68e-7 | 2.68e-7 |

Peak 0.76, so 2.68e-7 is about 129 dB below the loudest sample, and no larger than `main` differs from itself. Muting Drum Bus, Sampler and Synth in turn changed the export by 0.31, 0.07 and 0.72, so all three were sounding. The two saved files differ only in the version label and the time stamp.

The suite's r10 is still pinned to `b678bf7` (EXP 0.3.41.1 Bar tidy), two releases back. That means the suite never compares this build with `main` directly; it shows Returns plus Controllers together left an old project's sound alone. I also ran r10 once with `SAME_SOUND_REF=origin/main`: PASS, 12 variants, largest difference 2.5e-7. Live (speaker) audio was not compared sample by sample.

**2. Untouched when unused (`probe_untouched.py`).** MIDI never enabled, against `main`, on every one of the eight pages plus the open MIDI & Keys and Project & tools menus, at 1366×900, 1100×800 and 390×844: the body's markup is the same (the manager is hidden, the Guide entry is rewritten); the only boxes that differ are the title block (30.5 px wider for the longer label), the footer label and the Guide body; the only pixels that differ are the label (about 498 pixels). Nine other Looks at 1366 px on Daybreak, Mixer and Synth: same. localStorage keys are the same as `main`; `shmungControllersV1` appears only after a controller setting is changed. On the phone nothing new shows. (The Effects page's moving Auto Filter dot and one phone summary line differ from run to run on `main` itself.) The `.key-map` "?" bubble: same as `main`.

**3. Pick-up and wobble, the parts that work (`probe_knobs.py`).** The recorded wobble (76–83) moved nothing in every state tried: Daybreak, Mixer and Synth pages, on-screen value inside the wobble, fast wobble, while another knob was turned, and for 15 s with Learn waiting. Pick-up from below and above, crossing in one jump, and the tag's words were right; the largest screen step while following was 1.3 values. A mouse change while following asks for pick-up again (no jump). Page change mid-move: the old control stops, the new one waits. Push encoder and MPK49 knob on the same control: no fight, largest single step 2 of 100.

**c9b: 17 of 24 passes.** Batch 1, machine busy with my other probes for part of it: **5 of 12**. Batch 2, nothing else running: **12 of 12**. The failures were "moved after the sweep ended" (two late values instead of one) and "the sweep itself was not followed to 80" (one value short). The values the test sends are fixed; only their timing changes. So the **app** is at fault, not the test: the rule times each message when the page gets round to it, and uneven gaps tip it into following a wobble value or dropping the last value of a move (S2). A real hand and a busy laptop give uneven gaps too.

**4. Push 2 (`probe_devices.py P1–P5`, `probe_manager.py G5`).** Touch notes 0–12: no sound, no Synth voice, no activity light, not learnable, with each MIDI target. The 16 pads land on the pad in the same screen position (16 of 16). The other 48 grid notes, and every note 13–35 and 100–127: silent, never lit. Lights: nothing sent before Enable MIDI; 67 messages on enable, all to the Live Port, 3 bytes, channel 1; nothing ever to the MPK49, the User Port or an unprofiled output; all off on the Off switch, a hidden tab, Turn MIDI off and a real navigation away (134 messages on the way out, all zero); nothing sent after unplugging; full redraw on replug. Flood: 16 pads on all 16 steps at 180 BPM for 10 s sent **34 messages in all, 17 in the worst second (51 bytes)**, because pads hit that fast simply stay white. That is safe. Encoders both ways, ±63 fast turns to both limits, tempo 40 and 220, master -60 and +12 dB (0.5 dB a click), swing, Play, Record, Metronome and their lights: as specified. Tap Tempo and User do nothing.

**5. MPK49 (`probe_devices.py M1–M3`).** Keys and pad notes (empty table) light the same pads and start the same sounds as `main` for 12 notes in each MIDI target; pad pressure ignored. Faders 13–19 move exactly the seven strips and 12 moves nothing; buttons 33–39 toggle exactly those mutes and 32 does nothing; the first effect return on screen is Filter. Transport 115–119 as specified. Clock: 200,000 clock messages cost 32 ms (0.16 microseconds each), no activity light; a pattern's hits and lead time (55 ms) were the same with 5,000 clock messages a second. Full level: a velocity-12 hit rose from a peak of 0.035 to 0.369, the same as velocity 127.

**6. MIDI manager (`probe_manager.py G1–G3`).** MPK49 listed first and the Push pad still plays its pad. Three rounds of unplugging and replugging in different orders: list right every time, settings kept, never swapped. Unplug or Off with notes held: released. Channel filter, Panic (sends nothing), Turn MIDI off, no-MIDI browser and refused permission: as specified, no pop-ups. A project file saved after using controllers (Full level on, a control learned) is identical to one saved without, apart from the time stamp.

**7. Learn (`probe_manager.py G4`).** Map by a real mouse press (the control does not move), override of the profile, kept after reopening the page, works for a control on another page (silently, no tag), survives unplugging mid-Learn, Forget, a dark Push pad learned onto a mute, MPK49 button 1 learned onto Play: all work. Not captured by touch notes, clock, start, stop or active sensing.

**8. Look.** Menu: nothing under 12 px, every target 44 px, live-text contrast 6.6:1 (Sky) to 11.2:1 (Storm), 2 px focus ring, no sideways scroll, fits the phone. Numbers: 5.2:1 to 10.3:1 where cleanly measured. Tag: 14.9:1 to 17.3:1. These agree with the finish report's table. Judged as the owner would: the manager is plain and tidy and does not look templated; the problems are S5, the orphaned words (C5) and the white tick boxes (C9).

**9. Elsewhere.** Undo and Redo: a knob move is one step, a run of encoder clicks is one step, Redo works, keyboard Undo with MIDI off behaves as on `main`. Autosave stores a knob move. No new `alert`, `confirm` or `prompt`. No console errors in any probe.

## Where the builders' reports are wrong, overstated or silent

- BUILD-REPORT "S2 deliberate-move rule, pick-up: MEETS" is overstated. No builder test rests the hand and turns again; M1 is not mentioned anywhere.
- BUILD-REPORT "S5 … never from … a sleeping knob: MEETS" is wrong for pad, mute and transport targets (S3).
- SPEC and both reports describe c9c as a slow turn "from asleep". It is not; the build report's limits section admits it, the test table does not.
- FINISH-REPORT says the tag goes "the moment the control is picked up, and when the knob falls asleep". Silent on a page change (C1) and on S6 (no tag for hidden controls).
- FINISH-REPORT on c9b: "failed once in seven". Here it failed 7 times in 12 on a busy machine and 0 in 12 on an idle one. The report did not decide whether the test or the app was at fault; it is the app.
- Guide and build report say a "transport button" can be learned; the top bar's cannot (S4).
- Neither report says five of Daybreak's eight start out of sight (S6).
- Not overstated: the contrast table, the 44 px and 12 px claims, "nothing new without a controller", the same-sound claim, and the lights. The 88 of 88 full-suite result was not re-run.

## What I ran

- Same sound: 5 cases × 2 builds × 2 exports (20 exports), plus 4 exports to prove content, plus r10 once against `main` (PASS).
- c9b: 24 runs (17 pass).
- `probe_knobs.py`: K1 (7 wobble cases), K2 (30 sweeps), K3 (6 speeds), K4 (9 moves), K5–K9b, K10 (12 cases); `probe_rest_fader.py`.
- `probe_devices.py`: P1–P5, M1–M3. `probe_manager.py`: G1–G5. `probe_a11y.py`.
- `probe_untouched.py`: U1 (11 views × 3 sizes against main), U2 (9 Looks × 3 pages), U3 (107 widths × 2 modes × 5 Looks), U4.
- `probe_look.py` and `probe_marks.py`: measurements in ten Looks at 1366×900, five at 1100×800, Garden at 390×844.

## What I looked at (pictures viewed, not only measured)

- The open menu in eight Looks at 1366 px (Garden, Studio, Sky, Neon, Dark, Storm, Reggae, Primary), and with keyboard focus on a switch in the same eight; Learn on in Swiss and Regal; Garden at phone size.
- Numbers and tag on Daybreak: Garden, Sky, Dark, Swiss, Regal at 1366; Reggae at 1100; Garden phone.
- Numbers and tag on the Mixer: Garden, Sky, Neon, Storm, Primary at 1366; Swiss at 1100; Garden phone.
- Numbers and tag on the Synth: Garden, Studio, Storm, Primary, Reggae at 1366; Regal at 1100; Garden phone.
- The app as it opens with MIDI on (Daybreak Focus, Garden); Learn on with the menu closed; the tag left over a page change.

## What I did not check

- No real Push 2 or MPK49, no real MIDI port, no Windows port names, no second Push. Fakes only.
- Chrome for Testing 158, headless, on this cloud machine only. No Firefox, Edge, Safari, real phone, tablet or touch screen.
- The full suite (88 tests) was not re-run; of the builders' tests I ran only c9b and r10.
- Live audio against `main` sample by sample (exports only); test r4 not re-run.
- Push lights after a Look change or a pad colour change; the touch strip's pitch bend (read in the code only); lights when a real tab or window is closed (a navigation away was tested).
- The menu's normal state in Swiss and Regal, the menu at 1100 px, and the Daybreak, Mixer and Synth pages in the Looks not listed above were measured but not looked at. The `.key-map` "?" bubble was measured against `main`, not looked at.
- The menu with more than three controllers (scrolling).
- Four of my number-contrast readings per Look were taken while the number was hidden under the page's fixed top bar or a folded panel and read 1.0:1; they are not real and are left out of the figures above.
- `knobs_result.json` and `manager_result_*.json` hold only the last run of each probe; the figures in this report come from the runs' printed output.
