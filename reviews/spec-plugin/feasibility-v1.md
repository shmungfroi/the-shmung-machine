# Shmung Machine inside a DAW — feasibility v1 (17 Dec 2026)

Status: **HELD by Justin 17 Dec 2026** ("we'll hold off on the stand alone or plug in builds for now"). Nothing built. P1–P4 not answered; not to be raised until he does. Asked by Justin 17 Dec 2026: "usable as a native plug-in in all DAWs".

## The plain answer

A DAW cannot load a web page as a plug-in. The Shmung Machine is one web page whose whole sound engine is the browser's own audio system; a plug-in (VST3, Audio Unit, AAX for Pro Tools) is a compiled program the DAW runs inside itself. So "the same machine as a plug-in" means one of four routes, from free-this-week to a second product.

| Route | What you get | What you don't | Cost |
|---|---|---|---|
| **1. Beside the DAW** | Shmung in Chrome, its sound sent into any DAW on a spare pair of channels (your Apollo's Console virtual channels, or a free loopback driver for students), played from the DAW's MIDI tracks, locked to the DAW's tempo by MIDI clock | It isn't in the plug-in list; the DAW project doesn't save the Shmung project; no offline bounce | S to M: the machine needs MIDI clock in/out and an output-device choice. No new product |
| **2. A web-page host plug-in (someone else's)** | A third-party plug-in that shows a web page inside the DAW and passes its sound and MIDI across; Shmung would simply be opened in it | Depends on another company's product; the one found (Wax by AudioFusion) is listed as a beta, not yet released; not something to hand to students | Almost nothing to try: one evening's test on your Mac |
| **3. Our own wrapper** | A plug-in of ours that carries a hidden browser and captures its sound | Added delay, heavy, fragile across DAWs; shown possible as a 2018 research proof of concept, not as a product. Pro Tools (AAX) needs Avid's developer programme and signing; Mac plug-ins need Apple signing (paid yearly) | XL, plus upkeep for every DAW and OS update |
| **4. A true plug-in** | The real thing: in every DAW's list, saved with the song, automation, offline bounce, lowest latency | The sound engine must be rewritten outside the browser (the look can stay as it is: current plug-in frameworks can show a web interface over a compiled engine). Then there are two engines to keep sounding identical, for ever | Bigger than XL: a separate project of months |

## Recommendation

- **Now:** Route 1 as a small release after Controllers (it shares the MIDI work), and try Route 2 on your Mac the day it can be downloaded. That gets the machine into your Ableton sessions this term.
- **Not now:** Routes 3 and 4. Decide on Route 4 only when the laptop version is finished and its sound has stopped changing, because every later change would have to be made twice. The low-latency engine work already planned (audio-thread pad engine) moves the sound code towards a form that is easier to carry into a plug-in, so that work is not wasted either way.

## Decisions needed

| id | question | recommendation |
|---|---|---|
| P1 | Accept Route 1 (beside the DAW, tempo-locked) as the DAW answer for now? | Yes |
| P2 | Build order: Controllers → DAW link (clock + output choice) → Release B Input → latency engine? | Yes |
| P3 | Shall I check Route 2 properly (is the host plug-in released, what it costs, does Shmung run in it) and report? | Yes, report only |
| P4 | Park the true plug-in (Route 4) in the log as a future project, to revisit when the laptop version is finished? | Yes |

## Not checked

No plug-in was built or installed. Route 2's product was found in a listing only, not tried. No DAW was run. Costs of developer programmes were not priced.

📏 Route 1 size: M — like "0.3.41 Bar". Route 4: not sized from this log; nothing here is comparable.
