# Probe report 1 — Chrome on Justin's Mac, 16 Dec 2026, about 11:10 pm

Run by Claude driving Justin's own Chrome (Claude in Chrome extension) at his request; Justin allowed the microphone and spoke into the mic.
Read from the probe page's own state. The page's plain-text report could not be copied out through the extension, so this is a transcription of
the same numbers, not the pasted report. Audio probe 1 at commit 41eee0d, https://audio-midi--the-shmung-machine.netlify.app/probe/

- Browser: Chrome 159, macOS. Secure page yes, isolated page yes. Output-device choice for the whole engine: offered.
- Engine: 48,000 Hz, running, base latency 5.33 ms, output latency 8 ms, output channels 2 in use, **up to 32 available** (default output is the Apollo).
- Inputs listed: iPhone Microphone; MacBook Pro Microphone (Built-in); Universal Audio Thunderbolt (PCI); Default - MacBook Pro Microphone (named, not opened).
- Outputs listed: Default - Universal Audio Thunderbolt (PCI); E2341 (DisplayPort); MacBook Pro Speakers (Built-in); Universal Audio Thunderbolt (PCI).

| Input | Asked for every channel: arrived in the engine | Browser says | Read straight from the track | Device says it offers (max) | Browser processing |
|---|---|---|---|---|---|
| **Universal Audio Thunderbolt (PCI)** (the Apollo) | **2** | 2 | 2 | **2** | echo cancellation off |
| iPhone Microphone | 2 (one channel copied to two) | 1 | 1 | 1 | off |
| MacBook Pro Microphone | no audio arrived (2 channels of digital silence) | 1 | 1 | 1 | off |

Today's 2-channel request and the exact-N request were not repeated for any device (2 or fewer seen; no device offered more than was seen).

Listening, Apollo, 10.5 s: 2 channels. Loudest peak: channel 1 −34.9 dB, **channel 2 −19.5 dB**. The track read the same two channels at the same levels.
No errors, no device changes, no input dropping out. MIDI not checked.

## What it shows

- **Chrome hands a page 2 channels from the Apollo, by every route.** The engine gets 2, the track carries 2, and Chrome reports the device itself as a
  2-channel device. The track-reader route that worked for a page-made 8-channel stream (test p19) does not help with the real interface.
- So in Chrome, Apollo input 4 cannot be reached directly. The Console I/O Matrix preset (decision A5) is the Chrome route.
- The microphone was arriving on channel 2 (consistent with the C414 being on Apollo input 2 since earlier in the evening; to be confirmed by Justin).
- Up to 32 output channels are available to the page on the Apollo, which matters for later output work.

Still needed: the same run in Firefox and Safari (Claude cannot drive those), and optionally iPhone Safari.

## Update, 11:11 pm: the page's own report, pasted by Justin

Saved exactly as pasted in `chrome-mac-2026-12-16-report.txt`. It confirms every audio number above (30.5 s of listening this time: channel 1 −34.3 dB, channel 2 −15.4 dB) and adds MIDI:

- MIDI inputs: Akai MPK49 Port 1, Port 2, Port 3. Outputs: Akai MPK49 Port 1, Port 2. No system-exclusive access asked for.
- Port 1 sent 488 messages: notes, note offs, controllers and channel pressure (aftertouch), on **MIDI channels 1 and 2**. Ports 2 and 3 sent nothing.
- The MPK49 was plugged in or switched on 22.8 s after the page opened, and the page saw all three ports arrive without a reload.

For Release D: one controller shows up as three inputs, so "take the first MIDI input" (defect G9) only works by luck of order; the MPK49 sends on two channels, so a channel filter matters; aftertouch arrives and the app ignores it today. Sub 37 and Push 2 were not connected.

## Update, 11:29 pm: Ableton Push 2 (second pasted report)

Saved exactly as pasted in `chrome-mac-2026-12-16-report-2-push2.txt`. Claude pressed Check MIDI in Chrome; Justin played the Push 2. Audio numbers unchanged.

- MIDI inputs now five: Akai MPK49 Port 1–3, **Ableton Push 2 Live Port**, **Ableton Push 2 User Port**. Outputs four: MPK49 Port 1–2, Push 2 Live Port, Push 2 User Port.
- **Push 2 Live Port: 911 messages** — notes, note offs, controllers, pitch bend and active sensing, all on **MIDI channel 1**. So pads, encoders and the touch strip all reach a web page in Chrome.
- **Push 2 User Port: 128 messages, active sensing only.** Nothing played arrived there.
- MPK49: nothing received in this run (not played).
- Over the 22-minute listen, Apollo channel 2 peaked at −1.6 dB and channel 1 at −20.3 dB.

For Release D: the Push 2 sends active sensing constantly on both ports, so an activity light must ignore it or it will never go dark; its playable data is on the Live Port, so "take the first input" (G9) would again pick the wrong thing with the MPK49 listed first; its touch strip arrives as pitch bend, which the app already maps to the synth. Lighting the Push 2's pads from the app would need MIDI out to it (Release F), not tested here. Sub 37 still not seen.
