# Audio & MIDI integration — framework v1 (Release A: audit and plan)

16 Dec 2026. Written from the commission brief (COMMISSION-BRIEF.md, as pasted by Justin). Audit of `main` at b678bf7 (EXP 0.3.41.1 Bar tidy).
Nothing built at the time of writing. **Update, 16 Dec 2026 (later the same day):** Justin answered A1–A7, all yes with every recommendation (LOG D1),
and Release A1, the probe, is built as a separate test page (release-a1-probe.md). No app file changed.

Who did what: one Claude session (claude-fable-5-2) read the code and the public documentation. No subagents, no test run, no hardware.
Every code finding below is a **self-check by reading**; nothing here has been tested on an Apollo, an iPhone, Safari or Firefox.

## 1. What exists today (line numbers are index.html)

Audio input (Daybreak Input bar)
- Device list from the browser, pick a device, refresh on plug/unplug (9153–9159, 10009). Chosen device and channel are saved with the project (6282).
- Channel picker, up to 8 channels, one channel at a time, fed through a splitter into one mono bus (9146–9149, 9206).
- Echo cancellation, noise suppression and auto gain are asked to be off (9205). The app never checks what was actually granted.
- Input trim −24 to +6 dB, input meter, Monitor switch, loopback devices blocked by name (9150, 9060).
- Capture into Daybreak runs on the audio thread (AudioWorklet), with an older fallback (9072–9077).
- iPhone audio session switched to play-and-record while input is on (9206).

Recording
- Master recorder: everything after the master limiter, stereo WAV, 16-bit, at the engine's sample rate, held in memory, stops itself at 10 minutes, file named shmung_recording_YYYYMMDD-HHMM.wav (10658–10676).
- Pattern export to WAV, rendered offline (8315).
- Pad and Sampler recording from the input use the browser's compressed recorder (Opus), not WAV (7704–7710, 7762).

MIDI
- One button. Takes the first MIDI input the browser lists (9783). All channels at once.
- Note on/off with velocity to pads, sampler or synth; pitch bend to the synth; controller 74 to synth cutoff (9796–9814).
- Nothing else: no device choice, no channel choice, no output, no clock, no transport, no learn, no panic, no activity light, no saved assignment.

## 2. Confirmed defects and gaps

| id | finding | evidence | priority |
|---|---|---|---|
| G1 | ChatGPT's finding is correct: the input is requested as `channelCount:{ideal:2}`. The picker can show 8 but only lists what the browser grants. | 9205, 9206, 9148 | Must |
| G2 | The app does not show or check what was granted (channels, sample rate, processing switches). A browser that keeps echo cancellation on would go unnoticed. | 9206 reads only channelCount and deviceId | Must |
| G3 | With Monitor off, the dry input does not reach the mixer, so the master WAV holds Daybreak's echoes but not the voice itself. With Apollo direct monitoring he would normally leave Monitor off. | 9122 (gate opens only when input on AND Monitor on), 6620–6623 | Must (decides the acceptance test) |
| G4 | No recovery when the input track ends (sleep, unplug). The Input bar would still say active. His Apollo is known to drop after sleep. | no `ended`/`mute` handler on the track | Must |
| G5 | Master recording is 16-bit only, stops at 10 minutes, and is held entirely in memory. | 10658, 10665 | Should |
| G6 | Pad and Sampler input recordings are lossy (Opus). | 7709 | Should |
| G7 | No output device choice. | no setSinkId anywhere | Should |
| G8 | Input is mono only; no stereo pair. | 9060, 9073 | Should |
| G9 | MIDI takes the first device only and swaps to whatever is first after any change; no channel filter; no panic. A second controller can't be chosen. | 9783 | Must for Release D |
| G10 | Every MIDI note-on waits on the audio start-up check before sounding (already noted in the latency-meter pause note). | 9798 | Should (Release D/latency step 3) |

## 3. Technical limits (from documentation, not tested here)

- **Chrome/Edge:** widely reported to hand a web page at most 2 input channels (the first two the driver presents), whatever is asked for. Chromium issue 40403559 has been open since 2015; a W3C thread of 22 Nov 2024 says the limit is hard-coded. Some 2026 projects claim more than 2 on some set-ups. Status today: **unknown until measured on Justin's Mac.**
- **Firefox (macOS):** Mozilla closed its multichannel bug as working on macOS. Likely to deliver all Apollo inputs. Not tested. Firefox has Web MIDI (asks to install a small permission add-on) but no Web Audio output-device choice.
- **Safari (Mac, iPhone, iPad):** no Web MIDI at all; no output-device choice; input limited to mono/stereo. Every iPhone and iPad browser uses Safari's engine, so the same applies there.
- **Output device choice (AudioContext.setSinkId):** Chrome and Edge 110+, Chrome on Android; not Safari, not Firefox.
- **Windows:** browsers use the shared Windows audio system, not ASIO. Channel counts and latency depend on the driver's Windows (WDM) side.
- A web page cannot see hardware names of channels ("MIC 4"), cannot change Console routing, and cannot reach the UAD driver directly.

## 4. Apollo Input 4 today, without new code (to be tested by Justin)

UAD Console → Settings → I/O Matrix (Thunderbolt Apollos only) controls which hardware input the Mac sees as driver input 1, 2, 3…
Make MIC/LINE 4 appear as driver input 1 or 2, save it as an I/O preset ("Shmung"), and keep the current layout as another preset ("Studio"). Then in Shmung: Input bar → Apollo → Channel 1 or 2. No cable moves.
Cost: while the Shmung preset is loaded, Ableton's input numbering changes too. This is the fallback if Chrome only gives 2 channels.
Alternative to test first: open Shmung in Firefox, where channel 4 may simply appear.

## 5. Recommended architecture

One device layer inside index.html (no new files), in three parts:
1. **Audio device manager**: lists inputs and outputs, opens a device asking for as many channels as it offers, then reads back what was granted and shows it plainly ("Apollo · 2 of 18 channels delivered by this browser"). Watches for the track ending and for plug/unplug; restores the saved device when it returns. Never shows a channel the browser didn't deliver.
2. **Input router**: mono channel or stereo pair → trim → meters per channel → dry bus. A "Record dry input" switch separate from Monitor, so the master WAV can include the voice without it playing back through the speakers (fixes G3 without feedback risk).
3. **MIDI manager** (Release D onward): device list, per-device on/off, channel filter, activity light, panic, saved assignments; later Learn, clock and transport.
UI: one **Audio & MIDI** panel opened from the existing Input bar and MIDI button, closed by default, advanced items behind a fold. Nothing new on the performance surface. Preview before any visual change (rule 6); visual finish by Fable.

## 6. Proposed releases

| Release | What | Size |
|---|---|---|
| A1 | **Probe** (BUILT 16 Dec, as a separate test page at `probe/`, see release-a1-probe.md): lists what this browser actually grants on this machine. Justin runs it in Chrome, Firefox and Safari with the Apollo and pastes the three reports. Decides everything in B. | S |
| B | Ask for all channels; show granted settings; per-channel meters; track-ended recovery and device restore; Apollo Input 4 by whichever route A1 proves | M |
| C | Record-dry switch, stereo pair, 24-bit and 32-bit float WAV, no 10-minute cap with memory guard, tails kept, file naming; WAV for pad/sampler recording; output device choice where the browser has it | L |
| D | MIDI devices, channels, activity, panic, stuck-note guard, saved assignments | M |
| E | MIDI Learn with pickup, ranges, invert, conflicts | L |
| F | Clock, transport, MIDI out to hardware | L |
| G | Compatibility matrix completed from real-device reports; native-app feasibility paper | M (documents) |

Each release: framework → approval → build on `audio-midi` → suite → one independent check → preview → Justin's "push".

## 7. Risks

- Chrome may never give more than 2 channels; then Input 4 depends on Console's I/O Matrix or Firefox. The app must say so honestly rather than list 8 channels.
- 2019 dual/quad-core i5: per-channel meters and 32-bit recording add load. Measure before and after, as with 0.3.40.
- Long recordings in memory can crash a phone tab. Needs a cap by memory, not by minutes.
- Dry-to-master while also direct-monitoring in Console doubles the voice in the headphones only if Monitor is also on; the record-dry switch must not feed the speakers.
- This commission overlaps the paused latency meter (branch `latency-meter`) and low-latency engine step 5 (live input) and step 3 (MIDI fast path). Order needs Justin's call (A6).
- The brief's "merge or deploy only with approval" matches rule 1; nothing changes there.

## 8. Decisions (all answered 16 Dec 2026: "all yes, go with every recommendation")

- A1. Run Release A1 (the probe) first, before any other build? Recommended: yes.
- A2. Probe as a button inside the live app's Input bar fold, or as a separate small test page on the side branch's preview link that never touches the live app? Recommended: separate test page (fastest, zero risk to students).
- A3. Fix G3 with a separate "Record dry input" switch (recommended), or make the dry input always go to the master recording?
- A4. Version name for Release B: EXP 0.3.42 Input? (The paused meter was also going to be 0.3.42.)
- A5. Accept "Chrome may need the Console I/O preset" as a pass for the acceptance test, if that is what the probe shows?
- A6. Order against the paused latency meter: this commission first (recommended, as the brief asks), meter after B or C?
- A7. The brief asks for specialist subagents and an independent ChatGPT review at the end of each release. Confirm: Opus builds engines, Fable does the panel's look and the independent check, ChatGPT review through REVIEWS.md after each release.

## 9. Test plan

Automated (tests/run.py, fake devices in tests/instrument.js): 2-, 8- and 18-channel fake inputs; channel identity (a tone on channel 4 arrives only as channel 4); granted-settings read-out; refusal; unplug and replug; track ended; record-dry on/off; WAV header, bit depth, length and tail; full existing suite 54/54; 20-step input sequence identical to `main` apart from intended changes.
Physical (Justin, plain checklist to be written with Release B): C414 on Apollo input 4 → Daybreak → master WAV in Chrome and Firefox; sleep/wake; unplug Thunderbolt; iPhone and iPad; MPK49, Sub 37, Push 2 from Release D.
A passing suite does not prove hardware compatibility.

## 10. Sources

- Chromium issue 40403559 — https://issues.chromium.org/issues/40403559
- W3C webrtc log, 22 Nov 2024 — https://lists.w3.org/Archives/Public/public-webrtc-logs/2024Nov/0191.html
- Mozilla bug 1393401 — https://bugzilla.mozilla.org/show_bug.cgi?id=1393401
- UA I/O Matrix — https://help.uaudio.com/hc/en-us/articles/25403673923220
- Web MIDI support — https://caniuse.com/midi
- AudioContext.setSinkId — https://developer.chrome.com/blog/audiocontext-setsinkid , https://caniuse.com/mdn-api_audiocontext_setsinkid

Not done in this step: the full seven-platform matrix (only the items above were checked), Android/Chromebook/Windows specifics, controller profiles (MPK49, Sub 37, Push 2), the native-app feasibility paper. These belong to Releases D–G.
