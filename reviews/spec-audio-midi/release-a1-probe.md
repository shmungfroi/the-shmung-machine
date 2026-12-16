# Release A1 — Audio probe 1 (spec, build report and Justin's checklist)

16 Dec 2026. Approved by Justin the same day: "My answers to A1–A7: all yes, go with every recommendation. Then build Release A1, the probe."
Branch `audio-midi`. The probe is a separate test page (decision A2). **No app file is changed**: `index.html`, `sw.js`, `manifest.webmanifest`,
`netlify.toml`, the icons, `fonts/` and `preview/` are identical to `main`.

## 1. Spec

Aim: find out, on Justin's own Mac and rig, what each browser really hands a web page from the Apollo, before anything in Release B is designed
around a guess. The question that decides Release B: **does the C414 on Apollo input 4 arrive as channel 4 in Chrome, Firefox or Safari?**

| id | The probe must | Test |
|---|---|---|
| S1 | Be its own page at `probe/` on the side branch; never loaded by, linked from or changing the live app | git diff against `main` |
| S2 | Play no sound, record nothing, send nothing anywhere, fetch nothing from another site | p1, p11 |
| S3 | List what this browser offers: microphone, device list, audio-thread processing, output-device choice, MIDI, recorder types, engine sample rate and latency, output channels | p2 |
| S4 | For every input the browser lists (the browser's "Default" double is named, not opened twice): ask for every channel with echo cancellation, noise suppression and auto gain off; read back what was granted; report **three numbers side by side**: what the browser says, the channels that really arrive in the audio engine (counted on the audio thread, and only once real audio has been heard and the count has held still), and the channels read straight from the track where the browser allows it. A silent stand-in is never called "arrived" | p2, p3, p13, p14, p15, p16, p17, p19 |
| S5 | Where more than 2 channels were seen, also ask the way the app asks today (2 channels); where the device says it has more than was seen, ask for exactly that number and record the answer or the refusal. When 2 or fewer were seen, today's request is not repeated and the report says so | p3, p4, p16 |
| S6 | Show a live meter for each channel, so talking into the microphone shows which channel it is; when the track carries more channels than the engine is given, meter the track's channels instead and say so; keep the loudest level per channel for the report; tell digital silence from a quiet live channel | p3, p18, p19 |
| S7 | Say plainly on the page when the device offers more channels than the browser passes on, and when browser processing stayed on | p4 |
| S8 | Never throw a browser pop-up; a refusal, no microphone, or an input that stops on its own gets a plain message with the next step, and is recorded | p5, p6, p10 |
| S9 | List outputs | p2, p4 |
| S10 | Optional MIDI check: list inputs and outputs, count messages per controller by kind and MIDI channel; say plainly when the browser has no MIDI | p7, p8 |
| S11 | One plain-text report with Copy and Download, a note field, and a detail block for Claude; no device identifiers | p9 |
| S12 | Look again re-runs cleanly and leaves only the listened input open | p11 |
| S13 | Family look (shmungfroi-design 1.0, unchanged copy), dark and light, phone and laptop; design checker with no FAIL | p1, p12, checker |

Not in scope: any fix to the app (G1–G10 wait for Releases B–D); output-device switching; recording; a test tone.

## 2. What was built

- `probe/index.html` — the page. `probe/shmungfroi-1.0.css`, `probe/fonts/`, `probe/trace-*.svg` — the shared design layer, copied unchanged.
- `tests/probe_test.py` — 12 tests (p1–p12), own runner, results in `tests/reports/audio-midi/probe/RESULTS.md`, screenshots beside it.

How the channel count is made honest: the browser's own statement (`channelCount` in the granted settings) is recorded, but the number the page
trusts is counted on the audio thread from the samples that arrive. The two are reported side by side, because they can disagree.

## 3. Results

- `python3 tests/probe_test.py`: **19/19 passed** (Chrome 158, headless, fake devices, served with the live site's isolation headers). Results in `tests/reports/audio-midi/probe/RESULTS.md`, four screenshots beside it (390 and 1366 px, dark and light).
- Design checker (`check_design.py --lab shmung`): 40 PASS, 0 FAIL, 0 WARN.
- App files against `main`: identical (no difference in `index.html`, `sw.js`, `manifest.webmanifest`, `netlify.toml`, icons, `fonts/`, `preview/`).
- Found while testing, worth knowing before the rig is even plugged in: in Chrome 158, a real 8-channel stream made inside a page reaches the
  **audio engine as 2 channels**, while a reader attached straight to the **track sees all 8** (test p19, no stand-ins). If the Apollo behaves
  the same way, Chrome may be able to reach input 4 by a different route from the one the app uses today. Not proven on hardware: the probe now measures both routes so Justin's report will say.

## 4. Known limits of the probe

- A pass on fake devices does not prove what a real Apollo, Firefox or Safari does. Only Chrome 158 on Linux (headless) was run here.
  Firefox and Safari have not opened this page at all yet; Justin's run is the first.
- Most 8- and 18-channel fakes are made inside the page's audio engine (after the point where a real interface's stream would arrive), so they
  test the counter and meters, not the browser. p19 is the exception: a real 8-channel stream through Chrome's own hand-over.
- Whether Safari's silent stand-in is exact zeros (the rule the count relies on) is untested. If it is not, Safari's line could over-count; the per-channel levels and the note field would still show which channels are live.
- The engine-start time limit (1.5 s) has no test and has not run on an iPhone.
- Firefox may refuse to connect an input whose sample rate differs from the output device's. The probe records that as a problem line rather than
  working around it. If it appears, set the Apollo as the Mac's output too and press Look again.
- The probe opens each input for about a second in turn. On some systems that can make an interface click or briefly change sample rate.
- A web page can't see Console's names for inputs; "Channel 4" is the browser's fourth channel, which the I/O Matrix can re-map.

## 5. Justin's checklist (about ten minutes)

Set-up: Apollo on and connected, C414 on input 4 with phantom power, Console as you normally have it (your usual "Studio" layout, not a special preset). Ableton can stay closed.

For each of **Chrome, Firefox and Safari** on the Mac:
1. Open the probe link.
2. Press **Start the probe** and allow the microphone.
3. Under **Listen**, check the Apollo is the chosen input. Talk into the C414. See which bar moves (or that none does). The line above the bars says how many channels this browser is giving the page.
4. Type what's plugged in where in the box, for example "C414 on input 4".
5. Optional: press **Check MIDI**, then play a key on the MPK49, the Sub 37 and the Push 2.
6. Press **Copy report** and paste it into the chat. Say which browser if it isn't obvious.

Extra, if you have two more minutes: on the iPhone, open the link in Safari and send that report too.
In Firefox, MIDI may ask to install a small permission add-on: allow it or skip MIDI there.

What the answers decide:
- Channel 4 moves in Chrome → Release B simply asks for all channels. No Console change needed.
- Only channels 1–2 in Chrome, but channel 4 in Firefox → Release B says so on the page; Chrome uses the Console I/O preset (decision A5), Firefox works directly.
- Only 1–2 everywhere → the Console I/O preset is the route in every browser, and the app must never list channels it wasn't given.

## 6. Who checked what

- Built in the main chat by Claude (claude-fable-5-2). Not an Opus agent: the probe is a small test page with no engine in it (named in LOG D2 because A7 routes engines to Opus).
- **Self-checks** by the builder: the 19 tests, the design checker, the four screenshots, the comparison of app files with `main`.
- **Independent check**: one separate Fable agent that did not build it, given the spec and the page. Report in `tests/reports/audio-midi/probe/INDEPENDENT-CHECK.md`.
  - First verdict **NOT READY**. F1 (Must): Chrome hands the counter a silent stereo stand-in before the device's first audio, and the probe could report that as "2 channels arrived". Also F2–F7 (Should).
  - F1–F7 fixed at 7a3b60c. Re-check of the fixes by the same agent: **READY WITH SHOULDS** (F1 fixed; no remaining route found to a silently wrong "arrived" number). Two Shoulds left: R1 (page wording when the track carries more than the engine gets) and R2 (the probe could not then say which channel has the microphone).
  - R1 and R2, and the small R3–R5, were fixed after the re-check (tests p18, p19). **Those last fixes are self-checked only**; no independent agent has looked at them.
- Not run by anyone: Firefox, Safari, an iPhone, a real Apollo, real MIDI hardware, the side-branch link itself (the build session could not reach that address).
- Agent usage: first check about 153k tokens, re-check about 179k (running total for the same agent).
