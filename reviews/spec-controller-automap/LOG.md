# Controller auto-map — decision log

| id | date | decision | Justin's words |
|---|---|---|---|
| D0 | 17 Dec 2026 | Request logged: once Returns is done, the app auto-mapped by controllers like the MPK49 and Push 2. Framework v1 written and sent for approval. Nothing built. | (request, 17 Dec, in the Returns chat) |
| D1 | 17 Dec 2026 | MIDI first; stand-alone and plug-in builds held. All recommendations accepted except the grid layout (C2), read as "the architecture"; Justin did not correct that reading when it was put to him. So C1, C3, C4, C5, C6, C7, C8 are yes as recommended. | "juist the midi first, we'll hold off on the stand alone or plug in builds for now. for midi i want all your recommendations except the archiotecture" |
| D2 | 17 Dec 2026 | Order: Controllers first, built 64-ready, then the 64-pad option as its own build. C2: one quarter of the Push grid is the 16 pads, the other three dark until the 64-pad option arrives. | "1 yes. 2 ok." |
| D3 | 17 Dec 2026 | T1 built: Light test and Controller map added to the probe page on `audio-midi` (test p20, probe file 20/20, self-check). Waiting for Justin's run before the Controllers build starts. | (covered by D1) |
| D4 | 18 Dec 2026 | T1 report in (`probe-reports/chrome-mac-2026-12-18-report.txt`, results in `T1-results.md`). Push 2 pads light through the Live Port with Live closed. Build started on branch `controllers` from `tests/reports/controllers/SPEC.md`: Opus agent builds, then Fable finish and one independent check. Three changes forced by the report, built and held open for Justin (E1–E3 below). | (report pasted 18 Dec 00:33; build approved D1–D2) |
| D5 | 18 Dec 2026 | E1: MPK49 pads use a **fixed** layout, not Teach pads (Teach pads removed from the build). The pad notes are still unknown, so the table ships empty until Justin re-runs the pads (P1 below). E2: knobs and faders **pick up** (no jump). E3: fader 1 is missing on his MPK49, so faders 2–8 and buttons 2–8 carry seven strips: Drum Bus, Sampler, Synth, Live Input, Daybreak Return, first effect return, Master; fader 1 and button 1 unassigned. E4: Full level kept ("keep" read as the answer to 4). Builder told while building; it updates SPEC.md. | "1 fixed. 2 pick up.3 one is missing \"1\". keep" |

## Open questions

| id | raised | question | status |
|---|---|---|---|
| C1–C8 | 17 Dec 2026 | See framework-v1.md | ANSWERED 17 Dec (D1, D2) |
| E1 | 18 Dec 2026 | MPK49 pads are **taught once** (Teach pads, about 30 seconds) instead of a fixed preset layout: the run showed 7 notes from 12 pads, a non-standard layout and no preset name. Changes the pads part of C4. Keep? | ANSWERED 18 Dec (D5): no, fixed layout |
| E2 | 18 Dec 2026 | Deliberate-move rule on knobs and faders, because MPK49 knob 4 (controller 25) sends values untouched. On waking, the on-screen control jumps to the knob's position. Keep the jump, or make knobs "pick up" only when they pass the on-screen value? | ANSWERED 18 Dec (D5): pick up |
| E3 | 18 Dec 2026 | MPK49: only seven faders sent anything (controllers 13–19). Is one fader dead, or was one missed? Mapped as 12–19 by sequence meanwhile. And the eight strips chosen for the faders and mute buttons (Drum Bus, Sampler, Synth, Live Input, Daybreak Return, two effect returns, Master): right eight? | PART ANSWERED 18 Dec (D5): fader 1 is missing. Seven strips chosen by Claude for faders 2–8 (second effect return dropped): still to be confirmed by Justin |
| E4 | 18 Dec 2026 | A **Full level** switch per controller was added because MPK49 pad hits arrived at 1–38 of 127. Off by default. Keep? | ANSWERED 18 Dec (D5): keep |
| P1 | 18 Dec 2026 | MPK49 pad notes for the fixed layout: Justin re-runs map steps 1 and 2 with the MPK49's Full Level on, and gives the preset name. | OPEN |
| T1 | 17 Dec 2026 | Justin's probe run: does a pad light through the Live Port or the User Port with Live closed; MPK49 preset and what its pads, knobs, faders, buttons and transport send. | ANSWERED 18 Dec (D4), except: MPK49 preset name not given; Push User Port light not answered; Push grid corners other than bottom-left not captured (on the physical checklist) |
