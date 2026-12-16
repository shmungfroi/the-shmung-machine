# Review 1 register: Daybreak clicks (ChatGPT, 16 Dec 2026)

Source: `REVIEW-1-chatgpt.md`. Full evidence: `DIAGNOSIS.md`. Code at b678bf7 (live `main`, EXP 0.3.41.1 Bar tidy).
Self-check by one agent (Claude Opus); no independent check yet; the WAV was not available, so nothing was
measured on the actual recording. Measurements are on the app's own code (offline) and the real app with a
sine input (headless Chrome). Nothing in the app was changed.

| # | Finding | Verdict | Evidence | Priority |
|---|---|---|---|---|
| F0 | The recording has conspicuous periodic digital clicks, not clipping (peaks below -9.8 dBFS) | **Accept** | Reproduced: Character 0.55 in the real app through its own recorder gave 16-60 clicks per 12 s; Total Dawn gave 0. Limiter and soft clipper are idle at those levels. Cause found: the fragment layer (F3, F1). | Must |
| F1 | Fragment start and end envelopes | **Accept in part** (end yes, start no) | 9364: release starts 35 ms before the buffer ends with a 12 ms time constant, so 5.4% (-25 dB) of the level is cut dead at every non-stutter fragment's end; near full level for fragments under ~60 ms (worst -9.9 dB in the Collapse log). Attack (8 ms exponential) produced almost no detections. Fix R1. | Must |
| F2 | Crossfading and overlap-add | **Accept in part** | No overlap-add exists; fragments are summed voices and overlapping is harmless. The one missing crossfade is at the stutter loop seam (F3). | (covered by F3) |
| F3 | Circular buffer read-head wrapping | **Accept** (as the stutter loop wrap; the 12 s ring's wrap is fine) | 9361: stutter fragments loop 0 -> loopEnd with no fade, so the read head jumps between unrelated samples every loop. Measured: 100% of clicks at Character 0.35 and 0.55, >99% at 0.8 and 1.0 (without crush/ring) sit on loop seams. Ring copy at 9355 wraps correctly. Fix R2: Fracture 65 -> 0, Rupture 592 -> 1, Collapse 2511 -> 5 clicks/20 s (harness). | Must |
| F4 | Playback-rate interpolation | **Contested** | Rate set once per fragment before start (9360), never changed mid-sound; Chrome's linear interpolation causes some aliasing on upward shifts, not clicks. | - |
| F5 | Parameter smoothing and abrupt state transitions | **Accept in part** | Steady playing is smoothed everywhere (setTargetAtTime 12-55 ms; delay time glides, 9123). One-off steps only on user actions: Clear echoes rebuild (9108-9115), Auto Filter type switch, Freeze/Hold resume join in the ring. Not periodic. Fix R3. | Could |
| F6 | Feedback-path saturation and internal gain staging | **Contested** | Smooth tanh, 4x oversampled, feedback max 0.98 (8642-8655). Real app at Feedback 95%: no saturator clicks. Side finding (not a click): the loop adds ~320 samples per repeat (192 measured from the oversampler), echoes drift ~7 ms late each repeat. Fix R5, separate decision. | Should (R5 only) |
| F7 | AudioWorklet scheduling and buffer continuity | **Contested** | Capture blocks ordered, none dropped; recorder copies ordered; fragments on the audio clock. Real app at Total Dawn through the recorder: 0 clicks in 12 s. 16-bit conversion is truncation without dither (inaudible; R4). | Could (R4) |
| F8 | Periodicities 36.8 / 73.7 / 57.5 / 106.7 ms, different per channel, compared with engine timings | **Accept in part** | All four fall in the stutter loop range (8-170 ms, random per fragment, by Character and pitch); 73.7 = 2 x 36.8 fits one loop an octave apart. Random pan per fragment explains the L/R difference. No fixed timer matches (recorder 170.7 ms, capture 10.67 ms, echo 600 ms); 5120 samples = 10 capture blocks is a coincidence with no mechanism. A kind-match, not a unique one: confirm by running `detect_clicks.py` on the WAV. | Must (confirm) |

## Proposed fixes for approval (none built)

| Fix | What | Priority |
|---|---|---|
| R1 | 3 ms raised-cosine fade in and out baked into each fragment's own samples | Must |
| R2 | Stutter loop: whole-sample loop end and a 2 ms fade before it (or R2b: seamless crossfaded stutter); owner listens at Collapse | Must |
| R3 | Soft edges on Clear echoes, Freeze/Hold resume and Auto Filter type change | Could |
| R4 | Recorder: round and dither the 16-bit conversion | Could |
| R5 | Compensate the echo loop's ~7 ms per-repeat latency (side finding) | Should (separate decision) |


---

**Note added 16 Dec 2026 (after R015 and the real recordings):** see `R015-FINDINGS.md`. The real WAVs confirm the
stutter-loop-seam mechanism at every cited time, but also show it inside the owner's own musical reference (2228) and only
at extreme settings, so "unintended" is not established. The verdicts above are kept as written; their **Must** priorities
for R1/R2 are superseded by a QUERY pending Justin's blind A/B test (R015 AUDIO-01, AUDIO-06). F1's buffer-end cause was not
found in the real files; troubleshoot_3's dense events have another, unresolved cause.
