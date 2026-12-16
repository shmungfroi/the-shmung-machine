# R015 reply: Daybreak audio artefacts and listening tests

**Responder:** Claude (Opus agent, one agent, working read-only on branch `daybreak-clicks`).
**Date:** 16 December 2026 (Sydney evening).
**Model:** Claude Opus.
**Prior involvement:** I wrote the REVIEW-1 diagnosis (`DIAGNOSIS.md`, `REVIEW-1-register.md`) earlier today, which called the stutter-loop seams unintended and proposed fixes R1/R2 as Must. Claude sessions also wrote Daybreak itself. So this is not independent of the code's authors, and I am checking my own earlier claim. ChatGPT's independent check of anything that follows is still needed.
**Code examined:** commit b678bf7 (EXP 0.3.41.1 Bar tidy). `git hash-object index.html` = 6d5f8833f366e1f258b1349f80cc5d01c197dddd, the blob R015 cites, so there are no differences. Line numbers below refer to it.
**Material:** all seven WAVs, read-only copies (48 kHz stereo 16-bit, durations and peaks match R015). Nothing derived from them is in the repo except numbers. Scripts: `tests/reports/daybreak-clicks/r015/` (run `run_r015.sh <wav folder>`). Raw numeric output: `tests/reports/daybreak-clicks/results/r015-real.txt` and `r015-harness.txt`.
**Limits:**
- The exact build, settings and seeds of each recording are unknown.
- I did not listen. These are signal measurements, not aesthetic judgements.
- These are self-checks.
- The harness renders the fragment layer only, not the full chain.
- My detector also fires on natural voice transients, so event counts are not click counts. Only the train tests below say what an event is.

## Summary

The sharp periodic events at every time R015 cites are **stutter-loop seams**. The same stretch of buffer is replayed with a hard wrap, period after period. This is confirmed on the real recordings: identical seam shape, a constant step size, and timing exact to half a sample. A voice, a decaying echo, dropouts and ring modulation are each ruled out for these trains.

The owner's **musical reference** (2228, 1:21–1:40) contains the same mechanism: a 47-event train at 10.65 ms.

The same mechanism, then, makes both the sound he likes and the "clicks". Whether a hard seam is a fault is an aesthetic question, so AUDIO-01 is a **QUERY**, not a FAIL. My REVIEW-1 "Must fix" is withdrawn pending Justin's blind listening test.

## AUDIO-01: smoothing at each wrap; loop length / rate versus measured periods; alternatives — **QUERY**

**Code [read].**
- 9361: `stutter = R() < clamp(v*.45 + shred*.72, 0, .96)`. Then `loop = true`, `loopStart = 0`, `loopEnd = min(buffer.duration, .008 + (1 - max(v, shred))*.12 + R()*.04)` s.
- So the buffer loop is 8–168 ms long. Output period = loopEnd / playbackRate.
- Rates (9359–9360) are 2^(n/12) for n in {−24, −19, −12, −7, −5, 0, 5, 7, 12, 19, 24}, i.e. 0.25 to 4.0. Possible output periods are therefore about 2 ms to 672 ms.
- **No smoothing at the wrap:** no fade or crossfade is baked into the samples (9354–9356), and the loopEnd is fractional.
- The only envelope is the outer one (9364): 8 ms exponential attack, then the release.

**Evidence on the real files [measured].** Method: `chains.py` finds chains of events spaced by one fixed period, which separates loops that overlap. The columns in the table mean:
- *Seam NCC*: how closely the waveform around each event matches the chain's first event (1.0 = identical).
- *Step CV*: the spread of step sizes across the train (0 = every step the same size).
- *Timing residual*: how far the event times wander from a perfectly regular train, in samples.

| File, time (R015) | Chain(s) found | Events | Seam NCC | Step CV | Timing residual | L vs R |
|---|---|---|---|---|---|---|
| 2231, ~0:03.35 | 1766.9 smp = **36.81 ms**; also 1227.5 smp (25.57 ms) on R; 73.6 ms = every 2nd seam, plus a separate 3533-smp chain (NCC 0.98–0.99) | 13 / 15 | 0.90 / 0.95 | 0.11 | 0.28 | same times, different gains |
| 2231, ~0:15 | 3536.0 smp = **73.67 ms** | 6 | **0.999** | **0.012** | **0.0** | same times |
| 2231, ~0:19 | two at once: 2758.1 smp = **57.46 ms** and 5122.5 smp = **106.72 ms**; R also has 2642 smp (55.05 ms) | 11, 5 (R +11) | 0.988, 0.985 (0.996) | 0.06, 0.01 | 0.50, 0.24 | the 55 ms chain is right-only: a panned voice |
| t4, 1:26.19 | 1215.46 smp = **25.32 ms** | 17 | 0.994 | 0.10–0.25 | 0.51 | R/L ≈ 1.2–1.4, constant |
| t4, 1:29.08 (also the coordinator's 618-sample trains) | 618.06 smp = **12.876 ms** | 33 | **1.000** | 0.01 over the first 9; 0.19 over all | 0.50 | R/L = 1.25, constant |
| t4, 1:51.83 | 880.5 smp = **18.35 ms** | 5 | 0.997 | 0.11 | — | R/L ≈ 2.5 |
| t4, 2:01.62 | 1591.6 smp = **33.16 ms** | 12 | 0.78 | 0.19 | 0.27 | R/L ≈ 2 |
| 2228, 1:27.5 (the musical reference) | 511.2 smp = 10.65 ms | 47 | 0.984 | 0.10 | 0.28 | — |
| *Control:* t1, 1:07 (voice, effects) | 717.7 smp | 6 | 0.84 | 0.06 | **1.41** | — |

**Interpretation.**
- Every R015-cited train has an exactly fixed period: residual ≤ 0.5 sample, which is the detector's quantisation, over up to 33 periods.
- Each train shows the same seam waveform every time (NCC 0.95–1.00 in most) and a near-constant step size.
- That is the signature of one buffer region replayed through a hard wrap.
- The whole period does not always repeat (whole-period NCC is 0.9–0.97 early in the 25 ms train and lower elsewhere). The loop is one layer among dry voice, echoes and other fragments.
- Left and right share the event times with a constant gain ratio. That is a mono fragment through `StereoPannerNode` (9367), which explains R015's "right and left emphasis differs".

**Loop length / rate.**
- Every measured period has at least one legal (loopEnd, rate) pair. For example:
  - 12.88 ms = a 12.88 ms loop at rate 1 (needs Character or Shred ≥ ~0.96), or 25.75 ms at rate 2.
  - 106.7 ms = a 106.7 ms loop at rate 1 (Character ~0.18–0.51), or 53 ms at rate 2.
- This check is weak: the code's range (2–672 ms) covers nearly anything. It is consistent, not discriminating.

**Alternatives tested.**
- *Source periodicity (voice pitch):* excluded for these trains.
  - Periods of 36–107 ms are 9–27 Hz, below any voice.
  - For the shorter ones (12.9–33 ms), timing stays within 0.5 sample over up to 33 cycles. The voice control above wanders by 1.4 samples, and a sung pitch drifts.
- *Filtering:* filters ring and smear; they cannot create a fixed-period event train.
- *Ring modulation:*
  - Sine ring (ring ≤ 62%) is smooth.
  - Square ring (> 62%; Character ≥ ~0.93 or the Ring control) gives steps every **half** period, 0.9–17.9 ms (oscillator 28–548 Hz, 9365). Their size follows the signal, so the step size would vary widely, which these trains do not show.
  - 25–107 ms is outside that range. 12.88 ms would need a ~39 Hz ring, which means a ring amount near 2%, which is a sine, not a square.
- *Crusher:* quantisation steps follow the signal's own level crossings; no fixed period. (A count of identical consecutive samples was tried and is uninformative: quiet passages dominate it.)
- *Dropouts:* none.
  - Across all 7 files: zero runs of ≥ 16 exact zeros next to signal above −50 dBFS, and zero exact repeats of consecutive non-silent 128-sample render blocks.
  - The recorder taps the graph (6610–6612, 10661), so speaker-side underruns cannot appear in these WAVs.
- *Echo repetition:* a click going round the feedback loop would shrink by the feedback factor each time (−8 dB per repeat at 38%). These trains keep a constant size.

**Where the files say something else (to keep it honest).**
- **troubleshoot_3** has about 70 detector events/s, but only 15–28 of ~5,400 sit in loop-like trains.
  - Its opening (2.8–7 s) is dominated by a fixed ~346–349 Hz event periodicity, with harmonics, and an inharmonic signal spectrum.
  - That lies inside the square-ring range at Collapse (337.6–402.4 Hz, 9365). But each fragment draws its own ring frequency, and the line holds steady for ~4 s, which argues against it.
  - **Cause unresolved:** candidates are square ring modulation, very short loops (an 8.6 ms loop at +19 semitones gives 2.87 ms), or Hold recirculating them. The performer calls this passage musically acceptable (0:40–0:58).
- **troubleshoot_1 and _2** have very few loop-like trains (1 each, at 5.7 ms and 6.5 ms). Their events are mostly voice transients.

**Intended behaviour.**
- The stage text promises this: Rupture is "stuttering, gritty"; Collapse is "stuttering, backwards and heavily crushed" (8856; Guide 5759).
- Nothing in the code or docs says whether the wrap itself should be audible.

**Uncertainty.** The cause is high-confidence. Whether it is unintended is unknown.

**What would falsify the leading hypothesis:**
- a cited train whose timing wanders by more than about 1 sample, or whose seam shape changes from event to event;
- the same trains with Character at Total Dawn or with stutter off;
- a recording of the same performance with the wraps treated (variant B below) that still shows the trains.

## AUDIO-02: stutter probability with Shred at zero; is there a true bypass — **QUERY**

**Code [read].**
- 9361: probability = clamp(0.45·Character + 0.72·Shred, 0, 0.96). The loop length uses max(Character, Shred).
- With Shred at 0, Character alone still gives up to 45% stutter, and the loop length still shrinks as Character rises.
- The control is labelled **"Shred / stutter"** (5687). The Guide lists it under "Extreme behaviours" (5759–5760). Both read as if Shred governs stutter; at 0 it does not turn stutter off.
- Worse, Shred is an *offset* that rides along with Character (8902–8906). Shred set to 0% at Character 50% becomes about 60% at Character 100%.

**Existing true bypass:** none for stutter alone. Only Character at Total Dawn or the fragment layer off removes it, and that removes all fragments.

**Intended?** Unknown. The probability formula mixes Character on purpose (the "workload curve" comment at 8901). The label suggests otherwise.

**Diagnostic isolation, no production change [measured, harness only].** `fragment_harness.py --mode nostutter` forces `stutter = false` but still draws the random number, so every other choice (timing, positions, pitch, pan, filter) is identical. Detector events per 20 s, without crush or ring:

| Character | App (L) | No stutter (L) |
|---|---|---|
| 0.55 | 65 | 0 |
| 0.80 | 592 | 3 |
| 1.0 | 2511 | 30 |

The residue at 1.0 is fragment ends and starts. For the live app, a test-only stutter-off hook could be added to `tests/instrument.js` (forcing `loop = false` on Daybreak sources) without touching `index.html`. Not built.

**Uncertainty:** whether the label or the formula is "right" is Justin's call.

## AUDIO-03: input → feedback → nonlinear stages → limiting → monitor → WAV tap; where overload could happen — **QUERY** (no output overload found; internal clamp points exist)

**Trace [read], with gains and nonlinear stages.**

1. **Input:** browser input with echo cancellation, noise suppression and auto-gain off (9205). Then channel select. Then **input trim** −24 to +6 dB (9060).
2. That splits three ways:
   - the pad-recording tap;
   - the **Live channel** (fader, pan), whose output goes to the **monitor gate** (0/1, Monitor checkbox, 9122, 6620–6623) and then into the master mix input;
   - Live's **Daybreak send** (default 100%, post, 6132), which feeds **delayInputGain** (0/1 when the delay starts; Hold 0, 9124).
3. **Echo line:** auto filter (pre) → **DelayNode** → HPF → LPF → HPF 10 Hz → LPF near Nyquist → **×0.25** → **tanh WaveShaper, 4x oversampled** (curve 0.5·tanh(x/0.5) over ±4; hard clamp only beyond ±4 at its input = beyond +12 dBFS before the 0.25) → **feedback** (0.98·f^0.85, max 0.98; Hold 0.998) → back into the delay. Same saturator output → auto filter (return) → **wet** (Echo level 0–1) → stereo chain → **outputBus**.
4. **Fragment layer:** a fresh buffer copied from the 12 s ring → playbackRate → **per-voice filter** (low-pass Q 0.7–8.7, and Web Audio low-pass Q is a resonance in dB, so up to +8.7 dB at cutoff; band-pass above Character 0.72) → **crusher WaveShaper** (when crush > 0.5%; **hard clamp of its input at ±1**) → **ring gain** (square up to 1.14 / −0.18) → **voice envelope** (peak 0.36–0.90) → pan → **transformGain** (sin-law mix × (0.42 + 0.72·Character), up to 1.14) → outputBus.
   - Up to 6 burst voices sum here.
   - `fragmentFeed` (0–0.8) can send fragments into the echo line.
5. **outputBus** (Whole Daybreak output −12 to +12 dB, default −4) → auto filter (post) → **Daybreak limiter** → Daybreak Return channel (fader, pan) → master mix.
6. **Master gain** → effects returns → **master limiter** → **×0.5** → **soft clipper** (identity up to 0.85 of full scale, then a tanh knee to 0.99) → **masterAnalyser** → speakers and **the WAV recorder tap**.
   - The WAV therefore includes the monitor, limiters and clipper, but not device-side underruns.
   - Daybreak limiter: 9064; master limiter: 6608–6609. Settings for both: threshold −2 dB, knee 2, ratio 12, 3 ms attack (6398–6406). Soft clipper: 6418–6424. Recorder tap: 6610–6612, 10661–10663.

**Limiter behaviour [measured, Chrome 158 OfflineAudioContext, `limiter_check.py`].**
- The app's limiter settings give **no gain reduction for inputs up to −2 dBFS** (output about −1.3 dBFS); reduction starts between there and full scale (0 dBFS in gives −0.44 out). Below that, a fixed **+0.74 dB makeup gain** applies.
- The Daybreak return passes two of them (+1.5 dB total), on every signal, all the time.

**Where internal overload could occur below 0 dBFS at the output.**
- The **crusher input** clamps at ±1. A fragment through a resonant low-pass (+8.7 dB at Character 1) clamps if the captured input peaks above about −8.7 dBFS at the resonance.
- The **input/interface** itself, before the browser.
- Float summing elsewhere does not clip. The feedback saturator only hard-clamps above +12 dBFS.

**What the recordings show [measured, `peaks.py`].**
- No file reaches the master clipper's knee (0.85 = −1.4 dBFS) or the limiters' action point.
- The hottest are troubleshoot_4 R at −2.59 and troubleshoot_3 L at −2.94. Their 10 ms block peaks thin out smoothly towards the maximum, with no pile-up under a ceiling.
- So **no output limiting or clipping** is evidenced.
- Internal clamping inside the crusher cannot be seen at the output once it is mixed, enveloped and summed. R015 is right that "no clipping at the output" does not prove a pass.

**What would distinguish internal overload from deliberate colour:** an instrumented render. Tap the crusher input and the saturator input through test hooks and log their peaks for one performance. Not built.

**2223 "marked rise around 1:35":** not examined (see Unchecked).

## AUDIO-04: default curve, scheduler, timer resets, first-event timing; troubeshoot_2 at 0:43 — **QUERY** (consistent with sparse scheduling; no activation failure evidenced)

**Code [read], 8901 and 9313–9338.**
- density = round(3 + Character^1.45 × 77) per minute.
- Gap = 60/density × (0.65–1.35), random.
- The first fragment after the layer turns on is 0.03 s + one such gap away (9323). It is never immediate.

| Character | Density /min | Mean gap | First fragment after enabling | Fragment level vs input (before −4 dB output) | Stutter chance | Voices |
|---|---|---|---|---|---|---|
| 3% | 3 | 20 s | 13–27 s | −33 dB | 2% | 1 |
| **8%** | 5 | **12 s** | **7.8–16.2 s** | **−27 dB** | 5% | 1 |
| 15% | 8 | 7.5 s | 4.9–10.2 s | −22 dB | 10% | 1 |
| 25% | 13 | 4.6 s | 3.0–6.3 s | −17 dB | 18% | 1 |
| 55% | 35 | 1.7 s | 1.1–2.3 s | −7 dB | 48% | 2 |
| 100% | 80 | 0.75 s | 0.5–1.0 s | 0 dB | 96% | 6 |

**Timer resets.**
- Moving Character re-plans only if the pending fragment is later than the longest gap at the new density (8906). So moving up shortens a long wait; moving down never resets.
- Passing through Total Dawn clears the timer (8906). Going up again starts a fresh 0.65–1.35× wait.
- Starting the delay also waits (9254).
- **Gap:** ticking **Enable fragment layer** fires a fragment at 120 ms (9300). Raising Character from Total Dawn does not.

**Lock:** "Lock fragments to tempo" snaps fragment times to the 1/16 grid, only while the transport runs (9315). It defaults to off.

**troubeshoot_2 around 0:43 [measured, `echo_lag.py`, numbers only].**
- From 40.4 s the signal decays smoothly from −30 to −79 dBFS over about 1.7 s. The decay rate fits an echo at ~252 ms with feedback near the default 38% (about −8 dB per repeat).
- Sound resumes at 42.6 s.
- From 43 to 48 s an echo is present: autocorrelation peak at 249–253 ms, r = 0.21–0.38, the same lag seen throughout the file.
- The detector finds only 4 sharp events between 43 and 46 s, and none from 46 to 61.9 s.
- So **the echo engaged**. What did not appear was audible fragments. That fits low-Character scheduling: at 8%, one fragment every ~12 s, about 27 dB below the input.
- I cannot read the Character value from the audio, so I cannot rule out a real failure. **Falsifier:** at a known Character with Repeatable on, a fragment-layer event log showing no scheduled fragment within 1.35 × the mean gap.

## AUDIO-05: what can be controlled independently today; promise versus behaviour — **QUERY** (four gaps)

| Process | Independent control today? | Note |
|---|---|---|
| Fragment layer on/off | Yes: Character > 2.5%, or the Enable checkbox (a boolean override) | Checkbox fires at once; Character waits (AUDIO-04) |
| Transform mix, size, activity, scatter, stereo, tape colour | Yes, as tweaks that ride along with Character | |
| Pitch shift | Yes: Pitch variation 0 leaves only 0 semitones (9359) | True bypass |
| Reverse | Yes: checkbox | |
| **Stutter** | **No** | Character contributes 0.45·v and the loop length (9361); "Shred / stutter" at 0 does not stop it, and Shred drifts with Character |
| Crush | Yes: 0 = bypass (< 0.5%) | Oversampling 2x/4x chosen automatically |
| Ring modulation | Yes: 0 = bypass | **Switches sine → square above 62%** (9365), not shown in the UI |
| **Voices (Burst multiplicity)** | **Partly** | Floor of 2 voices above Character 0.68 and 3 above 0.90, whatever the control says (9347) |
| Per-voice filter type and resonance | **No** | Band-pass above Character 0.72; Q 0.7–8.7 tied to Character (9362) |
| Echo saturation | Always on (smooth tanh) | Not destructive |

## AUDIO-06: would optional seam smoothing keep the raw mode and timing — **QUERY** (possible; the evidence does not yet warrant it)

**Measured in the harness: variant B = wrap treatment only** (`--mode wrap`). This means a 2 ms raised-cosine into the loop end and out of sample 0, with the loop end snapped to a whole sample; only on stutter voices.

| What was compared | Result |
|---|---|
| Schedule, rate and loop flags | Identical to A |
| Every sample outside stutter voices | Bit-identical to A (max difference 0) |
| Seam events (Character 0.55 / 0.80 / 1.0, L) | 65 → 0; 592 → 1; 2511 → 7 |
| Level inside stutter voices | −0.12 / −0.27 / −0.71 dB (the fades remove a little energy at each seam) |
| Loop period | Changes by up to 1 sample per loop through the whole-sample snap (rounding instead would halve that). Over a 1 s stutter of 13 ms loops this could add up to ~1.6 ms of drift |

**Trade-offs.**
- B removes the hard tick. On the evidence above, that tick is part of the gritty buzz Justin's reference contains (2228).
- At Collapse the soft edges gate 8–20 ms loops noticeably (−0.7 dB, a softer and buzzier repeat).
- "Raw mode" survives only if B is optional. R015 presumes no new control.

**Recommendation:** no build until the blind test below.

## Findings table

| ID | Evidence | Rule or expectation | Proposed action | Priority |
|---|---|---|---|---|
| AUDIO-01 | All cited trains are fixed-period loop seams: seam NCC 0.95–1.00 in most, residual ≤ 0.5 sample, constant step size, panned L/R. The musical reference 2228 has the same mechanism. troubleshoot_3's dense events are mostly something else (unresolved). | Keep purposeful grit; FAIL needs unintended behaviour | QUERY to Justin via the blind test. No DSP change. Withdraw REVIEW-1's R1/R2 "Must" | Must (test), no fix |
| AUDIO-02 | Stutter = 0.45·Character + 0.72·Shred; Shred 0 leaves up to 45%; Shred drifts with Character; no stutter-only bypass | Controls should do what their labels say | Decide the intent. Options: relabel, or make Shred the stutter control. Keep the harness/test-hook stutter-off for diagnosis only | Should |
| AUDIO-03 | No output limiting or clipping in any file; limiters add a fixed +0.74 dB each; internal clamps at the crusher input (±1 after up to +8.7 dB resonance) and the interface | Distinguish overload from colour before calling it a fault | Instrumented render with peak taps at the crusher and saturator inputs (test-only) | Should |
| AUDIO-04 | At 8%: 5 fragments/min, first one 7.8–16.2 s after enabling, ~27 dB below input. ts2 0:43: echo engaged; no audible fragments for ~18 s | Users expect Character to "engage" audibly | Decide: first fragment soon after Character leaves Total Dawn (as the checkbox already does), and/or a visual cue | Should |
| AUDIO-05 | Gaps: stutter (no control), voices floor, ring square switch hidden, filter type and Q tied to Character | Labels match behaviour | Document, or adjust labels and controls (Justin's decision) | Could |
| AUDIO-06 | Wrap-only B is bit-identical outside stutter voices, removes the seams, and changes stutter level by −0.1 to −0.7 dB and the loop period by ≤ 1 sample | Preserve raw mode and timing | Only if the blind test favours B. Then make B optional and use rounding, not truncation, for the loop snap | Could |

## Matched listening test (for later approval; nothing built now)

**Design.**
1. **One dry source per material**, rendered offline at 48 kHz through the fragment code extracted verbatim, with Repeatable seeds. Every random draw is fixed, so A and B share the same schedule, positions, pitch, rate, loop period, pan, envelopes, gain and effect settings.
2. **A** = unchanged code. **B** = wrap treatment only. **C** = stutter-off diagnostic (not a candidate; for reference).
3. **Materials:** (i) a smooth sustained tone; (ii) a vocal glide; (iii) a quiet decay; (iv) an intentionally destructive passage (Collapse, 6 voices, crush and ring as in troubleshoot_4). Each at Character 0.35 / 0.55 / 0.80 / 1.0.
4. **Logged per render:** every wrap time, the local step at each seam, and RMS just before and after each seam and per stutter voice. A–B identity outside stutter voices is checked by script.
5. **Untouched renders kept**, with checksums.
6. **Listening copies level-matched** (equal RMS over each clip; any match gain reported).
7. **Blind:** A/B order randomised per trial, with the key held by the coordinator. Justin rates preference and "anything changed in attack, pitch, rhythm or character". ChatGPT checks the numbers independently.

**Already covered by the existing harness** (`fragment_harness.py`, `detect_clicks.py`, `r015/ab_identity.py`):
- verbatim code extraction;
- seeded schedule;
- modes A, B (`--mode wrap`) and C (`--mode nostutter`);
- the per-fragment event log (start, rate, loop, loop end, stop, from which wrap times follow);
- the A/B identity proof;
- seam detection.

**Would need building:**
- loading a chosen dry WAV into the ring instead of a sine;
- rendering the full Daybreak chain (echo, limiters, master), not only the fragment layer;
- per-seam level logging;
- level-matched export;
- a blind presentation page.

**Source material:** the owner's dry takes should stay on his machine (privacy). The test can run locally on them, or on consented or synthetic sources.

## Where this changes my REVIEW-1 diagnosis

- **Confirmed:** the mechanism. Hard, unsmoothed stutter-loop wraps produce the cited periodic events, in the real recordings as in the harness.
- **Weakened:** REVIEW-1 called the seams *unintended* and made R1/R2 **Must**. The real material shows them at extreme settings where stutter and grit are promised, and inside the owner's own musical reference. Recordings at gentler settings (troubleshoot_1, _2) contain almost none. So unintended is not established: R1/R2 drop to a QUERY behind the blind test.
- **Not supported:** REVIEW-1's secondary cause (fragments cut before their release finishes, −25 dB) was not found or tested in the real files.
- **Contradicted in part:** REVIEW-1's framing that the clicks are essentially all stutter seams. In troubleshoot_3, loop-like trains are under 1% of detected events; its dense events have another, unresolved cause.
- **Correction:** my detector's counts on real voice include natural transients, so "clicks per second" figures from REVIEW-1's method overstate faults.

## Unchecked items and further source needed

- The exact build, settings and seeds for each recording, especially Character, Shred, Crush, Ring, Voices, Hold and Feed into echoes at the cited times. With these, each train's loop length × rate could be matched to one legal setting.
- **troubleshoot_3** cause (stable ~349 Hz event line at the opening; ring modulation, very short loops or Hold) is unresolved. Needed: its settings, or a short re-take with Ring at 0.
- **2223 rise at ~1:35** and wet/dry routing: not examined.
- **2228** fully: only the 1:21–1:40 train was examined.
- Internal clamping at the crusher input: needs an instrumented render.
- REVIEW-1's buffer-end truncation in the real files: not tested.
- No listening by me. No independent check (ChatGPT's comes next).
- Monitor on/off per recording: unknown. Its effect is only that the dry voice is in the WAV.
