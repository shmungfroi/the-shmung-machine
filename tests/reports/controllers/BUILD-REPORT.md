# EXP 0.3.43 Controllers — build report (structure and engine)

Branch `controllers`. Built 18 Dec 2026 by one Claude Opus 5.5 agent (`claude-opus-5-5`), started by the coordinator session from `tests/reports/controllers/SPEC.md`. Nothing went to `main`. A separate visual finish and one independent check come next (CLAUDE.md).

Every check below is a **self-check** by the builder. No independent check has been run.

## Spec changes received during the build

Relayed by the coordinator from Justin, 18 Dec 2026 00:37 ("1 fixed. 2 pick up.3 one is missing "1". keep"). All four are built, and `SPEC.md` was updated in the same commit as the first build (9890f92).

1. **MPK49 pads: fixed table, not taught.** No Teach pads button or flow. `MPK49_PADS` at the top of the profile code is plain data marked `FILL FROM OWNER'S RUN`, shipped **empty**. Until it is filled, MPK49 pad notes (any channel but 1) play by today's note mapping. Single pads can be mapped with Learn.
2. **Pick-up, not jump.** After a knob or fader wakes, nothing moves until the controller reaches or crosses the on-screen value (or comes within 3 of it). An on-screen change while following (mouse, project load, another controller) asks for pick-up again. Nothing new is shown while waiting (see B12).
3. **MPK49 fader 1 missing.** Faders 2–8 (controllers 13–19) = Drum Bus, Sampler, Synth, Live Input, Daybreak Return, Filter Return (first effect return in mixer order), Master. Buttons 2–8 (33–39) = mutes of those seven strips. Controllers 12 and 32 are unassigned and learnable.
4. **Full level** kept as specified.

The coordinator's matching edits to `reviews/spec-controller-automap/LOG.md` (D5, E1–E4 answered, P1 opened) were in the working tree and were included in commit 9890f92. I did not write them; I did not change them.

## What was built

All in `index.html`, one block placed where the old `enableMidi`/`handleMidi` were (search `EXP 0.3.43 Controllers`), plus the menu markup, a short structural CSS block, a Guide entry, and version labels.

- **MIDI manager.** Enable MIDI now lists every connected controller in the MIDI & Keys menu, each with an activity light, On/Off, Channel (All, 1–16), Full level and Forget, plus Learn, Panic and Turn MIDI off for all. Every switched-on controller is heard at once. Plug and unplug update the list straight away and never swap controllers. Settings are kept on the device (`localStorage` key `shmungControllersV1`, by controller name) and come back when a controller returns or the page reloads. Ports with nothing useful (MPK49 Ports 2 and 3, Push 2 User Port) are folded under their device and not listened to.
- **Ignored:** active sensing, clock, start/stop/continue and every other system message; Push touch notes 0–12; Push pad pressure; MPK49 pad pressure.
- **Push 2 profile.** Live Port only. `PUSH2_GRID` is a 64-entry table (note − 36 → pad slot or `null`); only the bottom-left 4×4 is filled, each Push pad in the same row and column as its on-screen pad. The later 64-pad build only fills this table. Lights: note-on on channel 1, published default palette indices only. Play, Record and Metronome buttons with lights; Tap Tempo and User unassigned; eight encoders drive the eight; Tempo ±1 BPM per click; Swing and Master encoders; touch strip stays Synth pitch bend.
- **MPK49 profile.** Keys (channel 1) go to Project → MIDI target, as today. Pads: fixed table (empty, see change 1). Knobs 22–29 drive the eight. Faders, mutes and transport per change 3 (115 back to the start while playing, 117 stop, 118 play, 119 Live record, 116 unassigned).
- **Any other controller.** Today's behaviour (MIDI target, existing note mapping, controller 74 → Synth cutoff, pitch bend), plus channel, Full level and Learn.
- **Deliberate-move rule and pick-up** for every absolute knob and fader, profiled or learned. Relative encoders and buttons are exempt.
- **The eight**, with quiet 1–8 markers (`.ctl-eight-mark`) only while a controller with a ready-made layout is on.
- **Learn.** Learn switch, touch a control on screen (fader, knob, select, pad, mute, Play/Stop/Live record/Metronome), move or press a controller control. Saved on the device per controller. Overrides the profile. Forget clears it.
- **Panic.** Releases all Synth and Sampler notes (same as Release all) and every held MIDI pad voice. Sends nothing except light redraws to the Push.
- **Guide.** "Keys & MIDI": the one MIDI line was replaced by eight plain lines. Nothing else was reworded.
- **Version** `EXP 0.3.43 Controllers` in `SHMUNG_VERSION`, title, description, eyebrow, footer, `sw.js` cache name and `tests/run.py` VERSION.

### The eight controls per page (S4)

| Page | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Daybreak, Pads, Sampling keyboard, Sequencer, Effects, Guide | Time (the note value in Tempo sync, the time slider in Free time) | Feedback | Echo level | Character | HPF | LPF | Width | Whole Daybreak output (Return level) |
| Synth | Attack | Decay | Sustain | Release | Cutoff | Resonance | Filter envelope | Level |
| Mixer (levels) | Drum Bus | Sampler | Synth | Live Input | Daybreak Return | Filter Return | Auto Filter Return | Master |

Daybreak: 1–4 are the four controls the page shows first, left to right; 5–8 are the first slider of each group under Echo → More, in its listed order (Tone, Space, Return level). Synth: the eight sliders of the envelope and filter row plus Level, left to right. All of these are builder's choices (B16–B18).

## Self-check against the spec

| Item | Result | How checked |
|---|---|---|
| S1 list, on/off, activity, channel, profile name, Full level, Forget | MEETS | c1–c5, c15; screenshot of the open menu (Garden) |
| S1 all on inputs heard at once; plug/unplug live; never swaps; returning controller gets its settings | MEETS | c2, c3 |
| S1 folded ports (MPK49 Ports 2–3, Push User Port) | MEETS | c1 (only MPK49 Port 1 and Push Live Port are listened to), menu screenshot |
| S1 activity ignores sensing, clock, touch notes | MEETS | c5 |
| S1 Panic | MEETS | c16 |
| S1 settings on the device only, never in the project | MEETS | c3 (reload), c14, c17 |
| S1 clock, start/stop/system ignored | MEETS | code (every status ≥ 0xF0 dropped first); c5 for sensing and clock |
| S1 MIDI target still works, decides keys for profiled controllers | MEETS | c2, c4, c13, c18, existing b1/b7/b8 |
| S2 deliberate-move rule, pick-up (change 2) | MEETS | c9, c10, c11 |
| S3 Push touch notes, 4×4 table matching screen, other 48 silent and dark | MEETS | c5, c6 |
| S3 Push lights: palette, dim when empty, white flash (pads, sequencer, screen), button lights, off on switch-off / MIDI off / pagehide, redraw, throttle | MEETS with B1–B3 | c7, c8. Page **hidden** (visibilitychange) is in the code but not tested in a real hidden tab |
| S3 Push buttons, encoders (relative both ways), Tempo, Swing, Master, touch strip, User | MEETS (Tap Tempo unassigned: the app has no tap tempo) | c8; pitch bend path unchanged |
| S3 MPK49 keys, pads (change 1), knobs, faders and buttons (change 3), transport | MEETS | c10–c13 |
| S4 the eight follow the page; markers only with a profiled controller on | MEETS | c10, c18 |
| S5 Learn: map, override, saved, Forget; never from touch notes, sensing, clock, sleeping knob | MEETS | c9 (wander not learnable), c14 (incl. touch notes) |
| S6 Guide | MEETS | c19 |
| Hard limit: no sound change | MEETS | full suite incl. r10 (12-variation same sound), see below; no audio engine line was changed |
| Hard limit: no sysex; nothing sent to a controller without lights | MEETS | `requestMIDIAccess()` called with no options; c7 and c16 (MPK49, Push User Port and an unprofiled output never receive anything) |
| Hard limit: before Enable MIDI / no controller, as 0.3.42 | MEETS | c18; full suite |
| Hard limit: phones: nothing new unless MIDI enabled | MEETS by construction (manager is `hidden` until enabled, markers only with a profiled controller on) | not run on a phone viewport |
| Hard limit: no alert/confirm/prompt | MEETS | c20 counts dialogs; code has none |
| Version label everywhere | MEETS | b9 |

| Test | Result |
|---|---|
| c1–c20 | 20 of 20 PASS in the full run on `c30dae7` |

## Full suite

- **Full suite, commit `c30dae7`** (`CHROME=/usr/bin/google-chrome REPORT_BATCH=controllers python3 tests/run.py`, Chrome for Testing 158, headless): **82 of 84 PASS** (`tests/reports/controllers/RESULTS.md`). All 20 new c-tests passed, and so did r10 (the 12-variation same-sound test) and the other unreliable test, b3.cold_start_light_save_keeps_kit.
  - **a2.inside_the_echoes_shows_the_real_repeats FAIL** ("repeats do not fade: heights [43, 29, 29, 17]"): one of the two tests known to be unreliable on a busy machine. Re-run alone on `a52eb66`: **PASS**.
  - **i16.top_bar_height_and_title_position_match_main FAIL**, a real regression from this build: in Daybreak Focus at 761 px, in the nine Looks other than Garden, the longer label ("EXP 0.3.43 Controllers") wrapped to two lines because the title block was squeezed 3 px short, making the top bar 58.55 px tall instead of 47. Fixed in `a52eb66` with one CSS rule (from 761 px, in Focus mode, the title block does not shrink; nothing else in the bar moved). Re-run on `a52eb66`: **PASS**.
- **Re-runs on `a52eb66`** (`REPORT_BATCH=controllers-reruns python3 tests/run.py a2 i`): a2 and all 17 Input-bar and header tests (i1–i16 incl. i10b): **18 of 18 PASS** (`tests/reports/controllers-reruns/RESULTS.md`).
- **Not run:** the full suite on `a52eb66` itself. The only change after the full run is that one CSS rule for the top bar in Focus mode, so I re-ran every test that measures the top bar and the Input bar, not all 84.

## Builder's choices (open questions for Justin)

- **B1 Push pad colours.** Ableton's published document lists only seven default palette entries (0 off, 122 white, 123 light grey, 124 dark grey, 125 blue, 126 green, 127 red); the rest of the palette can only be read or set with sysex, which this build may not use, and I did not guess other indices. Each on-screen pad colour is matched by hue to red, green or blue (unsaturated colours to light grey). In the Garden Look that gives rows 1–2 red (red and orange pads) and rows 3–4 blue (blue and violet pads). A richer match needs Justin to test more indices on his Push, or sysex. Keep?
- **B2 Empty pads** are dark grey (124), because no dimmer version of red, green or blue is published. Keep, or leave empty pads dark?
- **B3 Push button lights.** Play green while playing, Record red while Live record is armed, Metronome white while on; dark when off (no dim "available" glow). Keep?
- **B4 Tempo encoder.** The number changes at once; the tempo is applied 250 ms after the last click, because every tempo change restarts the pattern while playing (existing behaviour) and per-click changes would stutter. Keep?
- **B5 Encoder speed.** One Push encoder click moves a control by 1/127 of its range (at least one step); a list (Time) moves one choice per 3 clicks. Faster or slower?
- **B6 Full level** applies to drum pad hits only, not Sampler or Synth keys. Right?
- **B7 Activity light** shows messages that pass the channel choice (a controller on the wrong channel stays dark). Or light for everything except the ignored messages?
- **B8 Learn behaviour.** Touching a control while Learn is on picks it without operating it (a pad doesn't play, Play doesn't start). Learn stays on for the next mapping until switched off. A note can be learned onto pads and buttons, not onto sliders. A knob or button learned onto a button or pad presses it at values of 64 and up; a button sending only 127 works on every press. Buttons (127) are exempt from the deliberate-move rule in Learn.
- **B9 Learned encoders.** Only the Push's own encoders are treated as relative. An unknown controller's endless encoder learned onto a slider is treated as an ordinary knob.
- **B10 Turning MIDI off.** "Turn MIDI off" in the manager (needed for "all lights off on MIDI disabled"). MIDI is still not remembered across visits: Enable MIDI is pressed each visit, as today.
- **B11 Wobble after a real move.** The spec rule keeps a control awake while it moves more than 3 within 1.2 s. MPK49 knob 4 wobbles across 76–83, so after you really turn it and it picks up, the wobble can keep it awake and nudge its control by a few steps until the control is changed on screen. A stricter "stay awake" rule would stop this. Change it?
- **B12 Pick-up hint** (from change 2): nothing is shown while a woken knob waits to pick up. A quiet "turn up / turn down to pick up" hint is a question for the visual finish.
- **B13 Panic** does not stop the transport, the Daybreak delay or computer-keyboard notes. Right?
- **B14 Unplugging** a controller, switching it off or turning MIDI off releases the notes and pads it was holding (no stuck notes).
- **B15 Two identical controllers** (same name) show as one entry; the second one's ports are folded and not heard.
- **B16 Daybreak's eight** (table above): Time, Feedback, Echo level, Character, then HPF, LPF, Width, Whole Daybreak output from under More.
- **B17 Synth's eight**: Attack, Decay, Sustain, Release, Cutoff, Resonance, Filter envelope, Level.
- **B18 Mixer's eight** follow the spec's list, so 1 is Drum Bus and 8 is Master, but Master is the leftmost strip on screen. Renumber in screen order (Master first)?
- **B19 Rewind (MPK49 115)** while stopped does nothing (stopping already returns to the start).
- **B20 Light timing.** State lights (Play, Record, Metronome, flashes) follow within about 150 ms; a Look or pad-sound change reaches the Push within about a second (pad colours are read once a second to keep the page light).
- **B21 Words** in the menu: "Ready to play: layout built in", "Plays the MIDI target", "Also on this controller: …", "Every controller that is on plays at the same time.", "No controller found. Plug one in: it appears here.", the Learn toasts, "Panic: every note released", and for Safari "This browser has no MIDI for web pages (Safari has none). Use Chrome or Edge on a computer." All for approval.
- **B22 Undo.** Changing a controller's On, Channel or Full level is a device setting: it is not an Undo step and doesn't mark the project changed. To do this I added `.midi-manager` to the four places the history code already skips `.pro-saves,.pro-ask` (one line, history code only).
- **B23 Markers** sit in the top-right corner of each control (absolute, so nothing on the page moves). On the Synth at 1400 px, marker 6 sits close to the word "Resonance". Placement and look are for the visual finish.

## Noticed, not changed (rule 4)

- Any `.key-map` paragraph becomes a "?" help bubble (`HELP_SEL`). The MIDI menu's existing note "Computer keyboard switches are beside the Sampler and Synth keyboards." is therefore shown only as a "?". I used `.small-note` for the manager's own note so it stays readable.
- Controller 74 → Synth cutoff (existing, for controllers without a layout) bypasses the deliberate-move rule and jumps. Kept as today's behaviour.
- Any tempo change restarts the pattern while playing (existing); see B4.
- The same-sound baseline in `tests/run.py` is pinned to EXP 0.3.41.1 Bar tidy (b678bf7), not to 0.3.42 Returns (the last release). Left as is.
- The Push sends pad pressure (polyphonic aftertouch); it was already ignored and still is.
- **Open item C15b got wider** (Full Machine, 761–965 px, waiting for Justin since 13 Dec): with the longer label, i16 now finds the top bar one label line taller than `main` at 11 of its measured widths (Returns: 2). The test allows exactly one line in that band, so it passes, but more widths are affected. Not changed, because the decision on that band is Justin's.
- The version label grows with every name; a shorter build name would avoid both the C15b widening and the Focus fix above.

## What was not run

- No physical Push 2 or MPK49 (fakes named exactly like the real ports, with active sensing and clock). Justin's physical checklist still applies, including the Push grid corners other than bottom-left.
- Windows port names: the fold rules assume Windows calls the extra ports "MIDIIN2 (…)" / "MIDIOUT2 (…)". Not seen on a real Windows machine.
- A real hidden tab (visibilitychange to hidden) for the lights; only `pagehide`/`pageshow`, MIDI off and switching the Push off were tested.
- Firefox, Edge, phones, tablets, touch screens (Learn by touch), and Looks other than Garden for the menu (one Garden screenshot of the menu and of the markers on Synth, Daybreak and Mixer).
- The 64-pad option (not in this build).
- No independent check.
- No USAGE.md row yet: the batch is not published.

## Files

- `index.html` (controller block, menu markup, CSS block incl. the Focus title-block rule, flashPad hook, `initControllers()` in `init`, history skip list, Guide, version labels)
- `sw.js` (cache name and comment)
- `tests/instrument.js` (fake controllers, no-MIDI browser, oscillator count), `tests/run.py` (VERSION, c1–c20)
- `tests/reports/controllers/SPEC.md` (spec changes 1–4), this report, `RESULTS.md`

## Follow-up fixes (18 Dec 2026, coordinator's request after reading this report)

Same agent (Claude Opus 5.5, `claude-opus-5-5`). Code commit `41bb37c`. Self-checks only. B1–B10 and B12–B23 above are unchanged.

**1. B11 fixed: staying awake is stricter** (`ctlMove` in `index.html`; SPEC S2 reworded to match).
- Once awake, a value is followed only if it goes further in the direction of the move than the move has gone so far.
- The first value that doesn't (a repeat or a step back) means the hand has stopped. From then on nothing the control sends moves the screen, and it falls asleep 0.9 s later (1.2 s at most after the move last went further).
- While stopped, only a move of 8 or more from where it stopped is followed again. A deliberate turn back still works; a wobble within 8 of the resting point can neither move anything nor wake the control.
- If a move suddenly slows to less than half its pace (a fast sweep ending in a wobble), the slower values are on probation. They are followed only from the third one in a row that keeps going the same way. A steady slow turn is followed value for value; the start of a wobble is not.
- Learn uses the same rule: Learn still fires only on a wake, and a wobble after a real move can no longer wake.
- One side effect: when a fast move slows suddenly to a slow turn, the first two slow values are skipped and the screen catches up on the third. That is a jump of up to 3 controller values (largest seen in c9c: 3.8 values on Feedback's 0–100 scale).

**2. The hidden-tab path is now tested** (c7b). The app code was not changed for this.

**Tests added**
- **c9b:** after a real sweep to 80, 3 s of wobble within 8 of it (a new value every 30–80 ms; mostly ±1 or the same, now and then ±3), run with 6 seeds fixed before the first run, sweeping up and down. Checks: at most one later change, within 300 ms; and the control is asleep (its change event, which commits the move) within 1.2 s.
- **c9c:** 10 values a second for 3 s, from asleep (a quick move of 8 wakes it first) and continuing an awake move. Checks: followed value for value from the first followed value, and no on-screen jump over 4 controller values (plus one rounding step of the 0–100 Feedback scale). It also checks a slow turn back after a 200 ms stop.
- **c7b:** tab hidden → all 64 pad lights and the button lights off, and kept off even when a pad is played; shown again → redrawn.

**Targeted results on `41bb37c`:** `python3 tests/run.py c` (REPORT_BATCH=controllers-dev, not kept) **23 of 23 PASS**: c1–c20, c9b, c9c and c7b. Typical figures:
- c9b: per seed, 0 or 1 later change at 14–18 ms; asleep after 900–1021 ms.
- c9c: from asleep, followed value for value from value 53 (third slow value); continuing awake, from the first value; turn back followed from 8 below the stop.
- Out-of-sample check, not part of the suite: 34 further seeds (7–40) never seen while tuning all met (a). I did tune the slowdown floor (40 ms down to 20 ms) after seed 2 failed on it, so the 6 seeds in c9b are not a blind test; seeds 7–40 are.
- Full suite not run, as instructed.

**Limits (a to c)**
- A "wobble" that steps the same way three or more times in a row at a steady pace can't be told apart from a slow deliberate turn, so it is followed. The random wanders tested here never did that.
- From fully asleep, a turn slower than the wake threshold (8 values in 400 ms, about 20 values a second) still does not wake the control. c9c wakes it with a quick move of 8 first, as the S2 wake rule requires.

## Fix round 2 (after the independent check)

18 Dec 2026, same builder (Claude Opus 5.5, `claude-opus-5-5`), from the coordinator's fix list after `INDEPENDENT-CHECK.md` (NOT READY). App code: `6e84807`. Tests and docs: up to this commit. Self-checks only. The server behind the session stopped once mid-round; the uncommitted tests survived and were committed as `a6405d8`. Not changed (as instructed): S5 (where the hint sits), S6 (which eight), S8 (top bar), B1–B23, and the other Coulds.

### The timed rule is withdrawn

The deliberate-move rule (asleep until 8 values in 400 ms, asleep again after a time) and my B11 follow-up (holding, probation, sleep timers) are removed completely. They made following depend on time:
- a control that agreed with the screen stopped being followed after a rest of more than about a second (M1);
- a turn slower than about 20 values a second never woke (M2);
- on a busy machine, uneven message gaps changed the result (S2, and c9b's unreliability).

In their place is your time-free slack filter (SPEC S2 rewritten in plain words).
- Each control keeps a window B wide; values inside it change nothing; values outside drag it.
- The filtered value is lo × 127 / (127 − B).
- Pick-up works on the filtered value, and a rest of any length changes nothing.
- B is profile data: MPK49 knobs 22–29 = 8; faders 12–19 = 3; everything else (and learned controls) = 3.
- The only timer left closes a turn's Undo step 1.2 s after the control last moved something, which also marks the project changed. It never decides what moves.

**One deviation from your rule, for you to accept or reverse.**
- Your rule places the window around the first value, with that value in its middle. That makes a wobble that happens to start near the edge of its range drag the window once, by up to 3 values. The hint then shows for an untouched knob, which your own wobble test forbids. It can also move the screen if the drag crosses it.
- Instead, until a control has shown where its window sits, every window that could still hold all its values so far is kept, and nothing moves. The window becomes known when only one fits, or when a value forces a real drag.
- It still never acts on the first message and is still time-free.
- Result: a wobble narrower than B never moves anything and never shows the hint, wherever it starts. c9a checks this with six different first values: 78, 76, 79, 79, 80, 77.
- Cost: a control's very first move after Enable MIDI takes up to B values before it moves anything. After that it behaves exactly as you specified.

### Finding by finding

| Finding | What changed | Test | Checker's probe, before → after |
|---|---|---|---|
| M1 rest, then not followed | No time in the rule; following lasts until something else moves the control | c9b (rests of 0.3, 1.3, 2, 5 s, then turns both ways, every message checked against a model of the rule; fader 2 fade-out after 2 s reaches -60 dB) | K10: turns after rests of 1.3, 2 and 5 s were never followed → every turn now followed (first change 8 values in, the slack). rest-fader: fade-out stuck at -3.5 dB → reaches -60 dB; push-up after a rest now followed |
| M2 slow turns ignored | Same | c9c (40 → 89 → 40 at 15, 60, 100, 200 ms a value) | K3: never followed at 60, 100, 200 ms → followed at all six speeds, from knob value 50 (the slack) |
| S1 ends and short moves | The scaling reaches 0 and 127; slack B, not 8, decides | c9d (fader at raw 6 pulled to 0 → minimum; knob at 121 → 127 → maximum; a move of B does nothing and B+1 moves; a single 0 → 127 jump followed) | K4: fader pulled shut, knob to full, the one-message jump, fast pull and push slowing at the end were not followed → all ok |
| S2 ends short, wobble after a stop | The screen holds the filtered stopping point | c9e (30 seeded sweep-then-wobble runs, knob and fader; the screen never changes after the sweep's last value and equals the filtered stopping point; 6 pulls to raw 0 end at exactly the minimum) | K2: see "not fully met" below |
| S3 Learn takes an untouched knob as a button | Knobs and faders need 10 of filtered travel since Learn was armed; buttons need 64 or more after a value under 32 (or a first-ever 127); relative encoders can't be learned as buttons | c9a (121–127 wobble with Learn on a pad: not learned; 76–83 wobble with Learn on a slider: not learned), c22 (learned exactly at 10 of filtered travel; 127 after 100 refused, 127 after 10 accepted) | K9b: learned onto pad 06 → not learned; K9 still learns a real turn |
| S4 Learn | Escape ends Learn, and so does Turn MIDI off; the top bar's Play, Stop and Record are Learn targets; `data-midi-learn="on"` on the root while Learn is on (nothing visual added) | c22 | not re-run (probe_manager G4) |
| S7 keyboard | On/Off keeps focus on the switch; with Learn on, Enter or Space on a focused control picks it without operating it | c23 (focus), c22 (Space on a pad, Enter on the top bar's Play) | not re-run (probe_a11y) |
| C1 hint left after a page change | The hint is now a state that clears at pick-up, on a page change (the eight also ask for pick-up again), and when the controller is switched off, unplugged or MIDI is turned off | c9f, c21 | not re-run |
| C2 stuck note on a Channel change | A Channel change releases that controller's held notes and pads | c23 | not re-run |

Also updated: c21 (the finisher's hint test). Its step "the hint goes when the knob falls asleep" no longer applies, so it now checks that the hint stays through a 1.4 s rest and goes at a page change. c9, c9b and c9c are replaced by c9a–c9f.

### Run counts (targeted only; full suite not run, as instructed)

- **One pass of every c-test** on `d32d47b` (app code as in `6e84807`): c1–c20, c21, c7b, c9a–c9f, c22, c23, **all pass**.
- **12 runs in a row of c9a–c9f, c21, c22, c23** (`fix-round-2/loop12.txt`): runs 1–6 on an idle machine, runs 7–12 with two `yes > /dev/null` processes loading both CPU cores.
  - c9a, c9b, c9c, c9d, c9e, c9f, c22 and c23: **12 of 12 each** (6 idle, 6 busy).
  - c21: **6 of 12**. All 6 idle passed; all 6 busy failed at "the page layout moved when the hint appeared". I reproduced the 1 px shift with no controller message at all: the page is still settling when c21 takes its first layout reading on a busy machine. It is not the hint and not this round's code.
- **c21 after the test fix** (it now waits for two equal layout readings before its baseline; commit `2420f65`): **12 of 12** (6 idle, 6 busy).

### Not fully met, or open

1. **S2 when the wobble goes past where the hand stopped.**
   - c9e's wobble stays behind the stopping point, within the slack (for an upward stop at R: R−B to R). There the screen never moves again.
   - The checker's K2 wobble wanders up to 3 values past the stopping point in the direction of travel. A slack filter follows those values: up to two later changes, at most 2.5 on the 0–127 scale, sometimes seconds later, then nothing more (the rest of the wobble fits the window).
   - So "never changes again" holds only for a wobble behind the stop.
   - K2 also reports "30 of 30 runs break 'ends on the knob value'". That probe line expects the screen to show the knob's raw value; under your rule it shows the filtered value, 2.5–5 below or above raw by design.
2. **Probe lines that judge against the old rule.** These "NOT FOLLOWED" lines are by design under your rule, and c9b and c9d check the intended values:
   - K10 down-turns end at 43.2 instead of 40 (the slack offset of a downward stop).
   - K4 "flick up and straight back" ends at 21.6 instead of 20 (same offset).
   - K4 "a move of 8 from rest": with B = 8 it takes 9, as your list says.
3. **The button rule can lock out an MPK49 button.**
   - The rule: 64 or more after a value under 32, or a first-ever 127.
   - The MPK49's buttons send only 127, one per press (T1). So a button that has been pressed once in this session can never be learned until the controller is unplugged and plugged back in. Switching it off and on doesn't reset it.
   - I followed the rule as written. Loosening it would let a knob resting at 127 be learned as a button again (S3).
4. **The deviation in window placement** described above.
5. **S4 "pads don't work while Learn is on" is unchanged.** Touching a pad while Learn is on picks it as a target; that's how Learn works. The `data-midi-learn` attribute is there for the visual follow-up to show it.
6. **Not re-run:** the checker's G4 (Learn), a11y, devices, look and untouched probes; c1–c20 only once each; the full suite.
7. **Noticed, not fixed:** on a busy machine the Daybreak page settles 1 px up after it first opens (no MIDI involved); seen while diagnosing c21.
