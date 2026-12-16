# Daybreak clicks: diagnosis (review 1)

Finding: `REVIEW-1-chatgpt.md` (ChatGPT's analysis of `shmung_recording_20261216-2231.wav`).
Checked against: `index.html` at b678bf7 (EXP 0.3.41.1 Bar tidy, identical to live `main`).
Nothing in the app was changed. All measurement scripts are in `tests/reports/daybreak-clicks/`.

**How this was checked.** Self-check by one agent (Claude Opus), not an independent check. I did **not**
have the WAV, so nothing here is measured on the real recording. Statements are marked **[measured]**
(rendered and analysed here) or **[read]** (from reading the code).

---

## In plain words

**What is clicking.** Character's *stutter* fragments. When Character is above Total Dawn, some fragments
are played as a short loop that repeats (the "stutter"). The loop jumps from its last sample straight back to
its first sample with no fade, and those two samples almost never match, so every repeat makes a tick. A
stutter loop lasts between about 8 and 170 ms depending on Character and on the fragment's pitch, which is
exactly the range of the gaps ChatGPT measured (37, 57, 74, 107 ms). Each fragment is thrown to a random place
between left and right, so the ticks are louder on one side than the other, which is why the two channels
showed different patterns.

**A second, smaller cause.** Ordinary (non-stutter) fragments are cut off when their sound runs out, but
their fade-out has only got about 95% of the way down by then. The last 5% is cut dead, which is a faint tick
at the end of a fragment; for very short, high-pitched fragments (Rupture and Collapse) the cut can be at
nearly full volume.

**What is not causing it.** The echoes (Time, Feedback, Echo level), the saturation in the feedback loop,
the input capture, the safety limiter and the master recorder. With Character at Total Dawn the real app,
recorded with its own recorder, made **no clicks at all** in 12 seconds **[measured]**.

**How sure.** Sure the stutter seams click: reproduced in the real fragment code, and in the real app
through its own recorder. Fairly sure this is what ChatGPT heard, because the timings fall in exactly the
stutter-loop range and the left/right difference has a clear cause, but the loop length is random for every
fragment, so no single timing "proves" it. Playing the actual WAV through the same detector would settle it.

**The fix (proposed, not built).** Fade each fragment in and out over 3 ms inside its own sound, and put a
2 ms fade just before the end of each stutter loop so every repeat starts and ends in silence. The
fragmenting, pitch jumps and stutter rhythm are untouched; the stutter becomes a soft-edged repeat instead of
a ticking one. In the offline test this took Fracture from 65 clicks in 20 s to 0, Rupture from about 590 to
1, and Collapse from about 2,500 to 5 (the leftovers are tiny) **[measured, harness only]**. It costs almost
nothing on a 2019 laptop or an iPhone. Your ear should decide one thing: whether the very shortest stutters
at Collapse still sound "right" with soft edges.

---

## 1. Signal path and timing map [read]

Line numbers refer to `index.html` at b678bf7.

**Input and capture.** The input (mic or interface channel) goes through `inputTrimNode` (9060), then to the
Live mixer channel and the pad-recording tap (9066-9069). What goes *into Daybreak* is `delayInputGain`
(9062), the gate that opens when the delay starts (gain set with a 12 ms smoothing, 9124) and is fed by the
Live channel's Daybreak send (6475-6477). `delayInputGain` feeds the echo line (9098) and the capture node
(9080). With "Capture from: Input + echoes" the echo return also reaches the capture node through
`captureEchoGain` (9065, 9104, level 0.8, 10378).

**Capture worklet (6434-6449, 9072-9078).** `ShmungCapture` runs on the audio thread, gathers 512 samples
(10.67 ms at 48 kHz), sends each block to the main thread with its RMS, and starts a new block. The main
thread writes each block into a 12-second circular buffer `db.ring` (9071; 576,000 samples at 48 kHz) in
`writeDaybreakRing` (6451-6458), wrapping the write index at the end. Blocks arrive in order (MessagePort is
ordered) and none are dropped. Writing pauses while Freeze is on, or while Hold is on with "Input only"
(6453). Fallback if worklets are unavailable: a ScriptProcessor with 1024-sample blocks (9076-9077).

**Fragment scheduling (9313-9338), main thread.** `scheduleNextFragment` runs a 40 ms `setTimeout` loop. Each
tick schedules every fragment due in the next 150 ms on the **audio clock** (`source.start(when)`), so timer
jitter does not move the sound; a fragment more than 50 ms late is skipped, not played late. Average gap
60/density seconds, randomised 0.65-1.35x (9314). "Lock fragments to tempo" snaps to the 1/16 grid (9315).

**Each fragment (`triggerDaybreakGrain`, 9343-9374), main thread.** For each voice in the burst:
- Length (9349): `fragmentMs` x 0.72-1.22, at least 128 samples. `fragmentMs` comes from Character
  (8901): 1250 ms at Total Dawn down to 130 ms at Collapse (tweak range 80-1800 ms).
- Where from (9351-9353): ending at the newest sample, pushed back by up to `scatter` x (1.5-6 s).
- Copy (9354-9355): a fresh `AudioBuffer` at the context's own sample rate, copied out of the ring, wrapping
  around the ring's end correctly. **No fade is applied to the copied samples.** Optional reverse (9356).
- Pitch (9359-9360): `playbackRate` set once, before start, to 2^(n/12) with n from
  {-24,-19,-12,-7,-5,0,5,7,12,19,24} within +/-`pitchVariation`. Never changed while playing. Chrome reads
  the buffer with linear interpolation.
- **Stutter (9361):** with probability `v*.45 + shred*.72` the source loops from 0 to
  `loopEnd = 8 ms + (1-max(v,shred)) x 120 ms + random 0-40 ms` (buffer time; divide by the playback rate
  for real time). **The loop wraps straight from loopEnd back to sample 0 with no crossfade.**
- Per-voice filter (9362): low-pass (or band-pass above Character 0.72), 450-17,000 Hz, Q 0.7-8.7.
- Timing (9363): burst voices are spaced `18 ms + (1-v) x 90 ms` apart plus a random 0-45 ms x scatter.
  Duration = buffer length / rate, or for a stutter `min(1.15 s, 0.18 + v x 0.75 s)`.
- **Envelope (9364):** from 0.0001 exponentially up to the peak (0.36-0.90) in 8 ms; release
  `setTargetAtTime(0.0001, start of release, time constant 12 ms)` beginning 35 ms before the end (but no
  earlier than 25 ms after the start). The source then stops at the end of its buffer (or, for a stutter, at
  duration + 80 ms).
- Extras (9365-9366): bit-crush WaveShaper (quantising, 2x/4x oversampled) and ring modulation (oscillator
  28-548 Hz, square above 62%) when Character or the Extreme controls raise them (from Character about 0.28
  and 0.42).
- Pan (9367): random within +/- stereo x (0.45 + scatter x 0.55), then into `transformGain`.

**Fragment layer level (9140).** `transformGain` = sin(transformMix x 90 deg) x (0.42 + 0.72 v), smoothed
18 ms, then to `outputBus`; `fragmentFeed` (0-0.8, 10377) can send fragments into the echo line.

**Echo line (9084-9106, 9117-9143).** `delayInputGain` -> auto filter (pre) -> `DelayNode` (max 8 s) ->
HPF -> LPF -> HPF 10 Hz -> LPF near Nyquist -> pre-gain 0.25 -> tanh WaveShaper (4x oversampled) ->
`feedbackGain` -> back into the delay. The saturator output also goes -> auto filter (return) -> `wetGain`
-> stereo chain -> `outputBus` -> auto filter (post) -> safety limiter -> Daybreak Return mixer channel.
- Delay time (8665-8669): 60/tempo x subdivision (sync) or 20-4000 ms (free). Changed with
  `setTargetAtTime`, time constant 25 ms (sync) or 55 ms (free) (9123): a glide, never a jump. There is no
  LFO on the delay time.
- Feedback (8652-8655, 9125-9126): 0.98 x slider^0.85 (max 0.98; Hold 0.998), smoothed 25 ms.
- Saturation (8642-8650): 0.5 x tanh(x/0.5) over +/-4 after a 0.25 pre-gain: smooth everywhere.
- Every level, filter, Q and LFO change in `updateDaybreakGraph` uses `setTargetAtTime` (12-25 ms).
- Auto Filter LFO modulates filter detune (9093-9096, 9132-9135): smooth.
- Stereo chain (10364-10374): Width splits the echo into an undelayed left and an 18 ms-delayed right
  (ping-pong: half the echo time); delay time smoothed 40 ms.

**Output protection.** Daybreak limiter (9064; threshold -2 dB, 3 ms attack, 0.1 s release, 6398-6406);
master soft clipper (6418-6424) only acts near 0 dBFS. With peaks below -9.8 dBFS neither was working.

**Master recorder (10657-10677).** `ShmungRec` worklet takes the master analyser output, collects 8192
frames (170.7 ms at 48 kHz) per channel, posts a copy to the main thread, which converts to 16-bit
(clamped to +/-1, scaled 32768/32767, truncated, no dither) and keeps the blocks in order. No block can be
dropped or reordered.

**Timers.** Fragment scheduler 40 ms; sequencer 25 ms (look-ahead 0.2 s); metronome 25 ms; effects tempo
poll 200 ms; recorder UI 250 ms; autosave 30 s. None of these place sound directly.

## 2. Engine periods versus the measured ones

| Engine period | Samples @48k | ms @48k | Samples @44.1k | ms @44.1k |
|---|---|---|---|---|
| Render quantum | 128 | 2.67 | 128 | 2.90 |
| Capture block (worklet) | 512 | 10.67 | 512 | 11.61 |
| Capture block (ScriptProcessor fallback) | 1024 | 21.33 | 1024 | 23.22 |
| Recorder block | 8192 | 170.67 | 8192 | 185.76 |
| Fragment scheduler tick | - | 40 (timer) | - | 40 |
| Fragment envelope attack / release time constant | 384 / 576 | 8 / 12 | 353 / 529 | 8 / 12 |
| Release starts before buffer end | 1680 | 35 | 1544 | 35 |
| Stutter loop, buffer time, Character 0.30 | 4416-6336 | 92-132 | 4057-5821 | 92-132 |
| Stutter loop, Character 0.45 | 3552-5472 | 74-114 | | 74-114 |
| Stutter loop, Character 0.55 | 2976-4896 | 62-102 | | 62-102 |
| Stutter loop, Character 0.65 | 2400-4320 | 50-90 | | 50-90 |
| Stutter loop, Character 0.80 | 1536-3456 | 32-72 | | 32-72 |
| Stutter loop, Character 1.00 | 384-2304 | 8-48 | | 8-48 |
| (any loop) / playback rate 0.25-4 (pitch -24..+24 st) | | 2-528 | | |
| Burst spacing, Character 0.45 / 0.55 / 0.80 / 1.0 | | 67.5 / 58.5 / 36.0 / 18.0 (+0-45 ms x scatter jitter) | | same |
| Fragment length (fragmentMs) Character 0 -> 1 | | 1250 -> 130 (x0.72-1.22, / rate) | | same |
| Stutter fragment duration Character 0.3 / 0.55 / 0.8 / 1.0 | | 405 / 592 / 780 / 930 | | same |
| Echo time, 1/4 at 100 BPM (default) | 28800 | 600 (+6.7 loop latency, see side finding) | | 600 (+7.3) |
| Echo 1/16 at 60 / 100 / 140 BPM | | 250 / 150 / 107.1 | | same |
| Stereo Width side delay | 864 | 18 | 794 | 18 |
| Oversampled WaveShaper latency (2x / 4x) [measured] | 128 / 192 | 2.67 / 4.0 | 128 / 192 | 2.90 / 4.35 |
| Ring modulator period (extreme) | | 1.8-35.7 | | same |
| Ring buffer length | 576000 | 12,000 | 529200 | 12,000 |

**Comparison.**

| Measured | Samples @48k | Best engine match | Confidence |
|---|---|---|---|
| 36.8 ms | 1766 | Stutter loop period (e.g. Character ~0.8 at pitch 0, or a 73.7 ms loop one octave up); also burst spacing at Character 0.79 | Likely (category match) |
| 73.7 ms | 3538 | Stutter loop period (Character ~0.45-0.79 at pitch 0). Exactly 2 x 36.8: the same loop an octave apart, or every second seam detected | Likely |
| 57.5 ms | 2760 | Stutter loop period (Character ~0.59-0.9 at pitch 0, or 86 ms loop a fifth up); burst spacing at Character 0.56 | Likely |
| 106.7 ms | 5120 | Stutter loop period (Character ~0.18-0.51 at pitch 0, or 71 ms a fifth down). 5120 = 10 capture blocks and = 1/16 at 140.6 BPM, but no mechanism links either to a click | Likely (loop); capture/tempo = coincidence |

No fixed engine timer matches: the recorder block (170.7 ms), capture block (10.67 ms), render quantum,
scheduler tick and the default echo time (600 ms) do not appear in the measured list. The stutter loop length
is random per fragment, so every measured value can be explained, but none uniquely: this is a match of
*kind* (a ticking loop in the 30-130 ms range), confirmed for certain only by running the detector on the WAV.
**[measured]** In the offline render the commonest gaps between clicks at Character 0.55 were 41.5, 55.3,
63.8, 66.0, 71.8 and 93.0 ms; in the real app at Character 0.55: 55.3, 62.4, 66.8, 74.7 and 99.5 ms.

## 3. The seven areas, and other causes

| Area | Verdict | Evidence |
|---|---|---|
| 1. Fragment start and end envelopes | **Confirmed defect (end)**; start not a problem | 9364: release starts 35 ms before the buffer ends with a 12 ms time constant, so the gain is still e^(-35/12) = 5.4% (-25 dB) of peak when the buffer runs out and the sound is cut. If the fragment is shorter than 60 ms (short fragment, high pitch), release begins at 25 ms and the cut can be near full level: worst case in the Collapse render -9.9 dB **[measured from the event log]**. The 8 ms exponential attack from 0.0001 produced almost no detections without crush **[measured]**. No fade is baked into the copied samples (9355), so any DC in the input also becomes a step. |
| 2. Crossfading and overlap-add | **Not the mechanism; missing crossfade at loop seams** | There is no overlap-add: fragments are independent voices summed. Overlapping voices are harmless. The only place a crossfade is needed and missing is the stutter loop (area 3). |
| 3. Circular buffer read-head wrapping | **Confirmed defect (stutter loop wrap)**; ring wrap fine | 9361: `source.loop=true`, loopStart 0, loopEnd at an arbitrary (fractional) point, no fade, so the read head jumps between unrelated samples every loop. **[measured]** In the noextras renders 100% of detected clicks at Character 0.35/0.55 and >99% at 0.8/1.0 sit on stutter loop seams. The 12 s ring copy (9355) handles its own wrap correctly (contiguous modulo copy). |
| 4. Playback-rate interpolation | **Not a problem (for clicks)** | Rate is set once before start (9360) and never changes mid-fragment; Chrome interpolates linearly. Upward shifts (x2-x4) can alias high content (a grit, not a click). |
| 5. Parameter smoothing and abrupt state changes | **Not a problem in steady playing**; a few one-off steps on user actions | All levels, filter settings, feedback and delay time use `setTargetAtTime` 12-55 ms (9121-9140, 10373, 10377-10378). Delay-time changes glide (a short pitch swoop), no zipper. One-offs [read]: Clear echoes rebuilds the echo line while sounding (9108-9115); changing Auto Filter type switches the filter instantly; resuming after Freeze/Hold leaves a join in the ring that a later fragment may contain. None are periodic. |
| 6. Feedback saturation and gain staging | **Not a problem** | tanh curve, 0.25 pre-gain, +/-4 range, 4x oversampling (8642-8650, 9089-9090); feedback max 0.98. **[measured]** Real app, Total Dawn, Feedback 95%, 15 s: no saturator clicks (the only detections were one input disturbance going round the loop, below). |
| 7. AudioWorklet scheduling and buffer continuity | **Not a problem** | Capture: ordered 512-sample blocks, none dropped (6436, 9074). Recorder: ordered 8192-frame copies (10659, 10665). Fragments use the audio clock (9368). **[measured]** Real app at Total Dawn through the app's own recorder: 0 clicks in 12 s (about 64 recorder block joins). |

**Other causes checked.**
- *Main-thread jitter of buffer sources:* not a problem; sources are scheduled ahead on the audio clock;
  a blocked main thread skips fragments, it does not click.
- *Sample-rate mismatch:* none; ring and fragment buffers both use the context rate; the browser resamples the mic.
- *delayTime jumps:* none; always smoothed (9123, 10373).
- *DC steps at fragment edges:* possible with an input that has DC (no fade on the copied samples); fixed by the same fade.
- *16-bit conversion:* clamp then truncate, no dither. Distortion near -96 dBFS, inaudible here. Not a click source.
- *Recorder dropped/reordered blocks:* impossible by construction (ordered port, copies); a dropped block would
  repeat every 170.7 ms, which is not in the measured list; and 0 clicks were measured through it.
- *Single input glitches recirculating:* **[measured]** in the 95% feedback run one 10 ms input disturbance
  (Chrome's fake microphone delivers 10 ms packets; almost certainly the test container, not the app)
  came back every echo (607 ms). A real interface dropout would do the same at the echo time. Relevant only if
  the owner's clicks also happen at Total Dawn.
- *Intentional steps:* bit-crush (from Character ~0.28) and square ring modulation (extreme) make staircase
  waveforms on purpose; the detector counts these too, which is why renders are reported with and without them.

**Side finding (outside the finding, not a click):** each echo arrives about 6.7 ms (48 kHz) / 7.3 ms
(44.1 kHz) later than the set time: 600 ms set, 607.3 ms measured between repeats **[measured once]**. 192
samples of it is the 4x-oversampled saturator inside the loop **[measured separately]**; the other ~128 is
probably Chrome's one-block delay in any feedback loop **[read/inferred]**. After 8 repeats the echo is about
50 ms behind the beat.

## 4. Measurements [measured]

Scripts (re-run everything with `tests/reports/daybreak-clicks/run_all.sh`, about 3 minutes; results in
`results/summary.txt` and `results/*.clicks.json`; audio renders are regenerated, not committed):

- `fragment_harness.py`: extracts `triggerDaybreakGrain`, the Character curve, fragment timing, seeded random
  and crush curve **verbatim from index.html**, runs them in headless Chrome (158) on an OfflineAudioContext
  at 48 kHz with a 220 Hz sine at -10.5 dBFS as the ring contents, Repeatable on (same fragments every run),
  20 s per setting, Character 0.15/0.35/0.55/0.80/1.00, each with and without crush/ring ("noextras"). Logs
  every fragment's start, rate, loop and stop. `--fix` applies the proposed remediation to the harness copy only.
- `app_record.py`: the real app in headless Chrome, fake microphone playing the sine, Enable input, Start
  delay, set Character, record with the app's own master recorder, save its WAV. (Context ran at 44.1 kHz here.)
- `detect_clicks.py`: per channel, second-difference outliers (above 8x local median and above 0.004, about
  a -48 dBFS step), merged within 3 ms; intervals; attribution to fragment edges. Runs on any 16-bit WAV.
- `waveshaper_latency.py`: impulse test of WaveShaper oversampling latency.

| Render (20 s, offline, exact app code) | Clicks L (R) | On stutter loop seams | Largest |d2| |
|---|---|---|---|
| Character 0.15 | 0 (0) | - | - |
| Character 0.35 | 9 (9) | 9 | 0.047 |
| Character 0.55 | 73 (73) | 73 | 0.080 |
| Character 0.55 noextras | 65 (65) | 65 | 0.120 |
| Character 0.80 noextras | 592 (597) | 591 | 0.172 |
| Character 1.00 noextras | 2511 (2749) | 2507 | 0.210 |
| Character 0.80 / 1.00 with crush and ring | 1181 / 4707 | 673 / 4272 (rest are crush steps) | 0.160 / 0.557 |

| Real app, own recorder (12-15 s) | Clicks L (R) | Note |
|---|---|---|
| Total Dawn, default Feedback 38% | 0 (0) | echo line, capture and recorder clean |
| Fracture (0.55) | 60 (60) first run; 16 (18) second run | random fragments differ per run; gaps 55-100 ms |
| Total Dawn, Feedback 95% | 5-6 | one input disturbance recirculating every 607 ms (see above) |

## 5. Proposed remediation (not implemented)

| # | Change (smallest) | What you'd hear | Risk to character | Cost | Test (pass/fail) | Priority |
|---|---|---|---|---|---|---|
| R1 | In `triggerDaybreakGrain`, after the copy/reverse and before start: multiply the first and last 3 ms of each fragment's own samples by a raised-cosine fade (lengthened by the playback rate so it lasts 3 ms of real time; at most a quarter of the fragment). Assign the buffer to the source after this. | Fragment endings lose a faint tick; short high fragments at Rupture/Collapse stop "snapping" off | Very low: envelope, timing, pitch unchanged | ~300 multiplies per voice on the main thread, at most ~50 voices/s at Collapse: microseconds. Nothing on the audio thread. Fine on a 2019 dual-core and an iPhone | Harness `--fix`, noextras, Character 0.15-1.0: no click on a "buffer end" or "fragment start" above |d2| 0.01. **Measured: PASS** (at most 3 tiny residues on fragment edges, |d2| <= 0.0074) | **Must** |
| R2 | For stutter loops: snap `loopEnd` to a whole sample, put a 2 ms raised-cosine fade (rate-scaled, at most a quarter of the loop) just before it, zero the two samples after it. With R1's fade-in at sample 0, every seam goes silence-to-silence. | Stutters become soft-edged repeats instead of ticking ones; rhythm and pitch identical | Low to moderate at Collapse only: 8-20 ms loops get proportionally more "gating", slightly buzzier/softer. **Owner decides by ear.** Alternative R2b: build the stutter as N copies with 2 ms equal-power crossfades (seamless, no dip; more memory, a little more code) | Same as R1 | Harness `--fix`, noextras: stutter-seam clicks Character 0.35/0.55 = 0; 0.8 <= 1/20 s; 1.0 <= 1/s, none above |d2| 0.01. **Measured: 0, 0, 1, 5-8 (max 0.0074): PASS** | **Must** |
| R3 | Clear echoes: ramp `wetGain` and `feedbackGain` to 0 over ~10 ms before rebuilding; Freeze/Hold resume: fade the first 3 ms written after resume; Auto Filter type: dip the filtered path for ~10 ms around the switch | One-off ticks on those buttons disappear | None | Negligible | Click detector on a recording of each action: 0 clicks | Could |
| R4 | Recorder: round instead of truncate, add TPDF dither | Nothing audible at these levels | None | Negligible | Bit-exact silence stays silent; noise floor ~-96 dBFS | Could |
| R5 | (Side finding) Subtract the loop's own latency (about 320 samples) from the delay time, clamped at the minimum | Long feedback tails stay on the beat instead of drifting ~7 ms per repeat | Changes echo feel slightly; owner check against the sequencer | None | Echo spacing within 1 ms of the set time over 8 repeats | Should (separate decision) |

Not proposed: changing playback-rate interpolation (not a click source), changing the saturator (clean),
changing scheduling (already on the audio clock), touching crush or ring modulation (their steps are the effect).

To decide by ear: R2 versus R2b at Collapse; whether any of the old "tick" was part of the sound you liked
(A/B renders: `run_all.sh` writes `renders/app_char055.wav` and `renders/fix_char055.wav` etc.).

## 6. What is needed from the owner

1. The WAV `shmung_recording_20261216-2231.wav` itself (drop it in this folder or send it). Running
   `python3 tests/reports/daybreak-clicks/detect_clicks.py <the wav>` will show whether its click gaps sit in
   the stutter-loop pattern.
2. The Daybreak settings used: Character (stage name or number), anything changed under More (Fragment size,
   Density, Pitch, Shred, Crush, Ring, Voices, Allow reverse, Lock to tempo, Feed into echoes, Capture from,
   Repeatable), Time mode and value, tempo, Feedback, Hold or Freeze, Width / Ping-pong, Auto Filter.
3. The input (laptop mic, USB mic, interface and channel), Monitor on or off, browser and device.
4. Whether pads, synth or the sequencer were playing at the same time.
5. Most useful single test: do the clicks happen with Character at **Total Dawn**? If yes, the cause is
   elsewhere (most likely an input dropout going round the echoes) and this diagnosis would need reopening.


---

**Note added 16 Dec 2026 (after R015 and the real recordings):** see `R015-FINDINGS.md`. Confirmed on the real WAVs: the
cited periods are stutter-loop seams (identical seam shape, constant step, timing exact to half a sample). Weakened: the plain-
language claim that they are unintended clicks; they also occur in the owner's musical reference and only at extreme settings,
so whether to treat them is Justin's ear decision (blind test), and R1/R2 are no longer Must. Not supported in the real files:
the secondary buffer-end cause. Caution: the detector also counts natural voice transients on real recordings.
