# Decision log — latency meter (step 1 of the low-latency engine)

Newest at the bottom. Justin's words quoted exactly. Open questions stay open until he answers; silence is not approval.

| id | date | decision | Justin's words |
|---|---|---|---|
| S1 | 8 Dec 2026 | Framework v1 written (framework-v1.md) from the USAGE.md handover. Nothing built. Waiting for answers to L1–L7. | "write the framework for the latency meter (step 1 of the low-latency engine)" |
| D1 | 8 Dec 2026 | Framework v1 approved with every recommendation: L1 extend the existing fold; L2 pads, computer keyboard, MIDI, synth keys, sampling keys; L3 include the microphone Tap test; L4 median / slowest 5% / worst over 50 hits plus Copy report; L5 folded by default; L6 targets set after the baseline; L7 baseline = Claude's desktop self-check plus Justin's Copy report from iPhone and laptop. Build as EXP 0.3.41 Meter on `latency-meter`. | "all yes" |
| D2 | 8 Dec 2026 | Meter build PAUSED by Justin until the Daybreak input-bar change is done. State: EXP 0.3.41 Meter core built (commit 649972a); tests m1–m8 written, m1, m2, m6, m7, m8 pass; m3 and m5 fail from test bugs, m4, full suite, BUILD-REPORT, independent check and docs not done. Everything pushed at 680a609 on `latency-meter`; see tests/reports/latency-meter/PAUSE-NOTE.md. When it resumes: rebase onto the input-bar build and renumber its version, since both batches would otherwise carry 0.3.41. | "pause the meter build until we update with this ui change." |

## Open questions

| id | raised | question | status |
|---|---|---|---|
| L1 | 8 Dec 2026 | Extend the existing Latency details fold (no new tab)? | CLOSED 8 Dec (D1) |
| L2 | 8 Dec 2026 | Paths in step 1: pads, computer keyboard, MIDI, synth keys, sampling keys? | CLOSED 8 Dec (D1) |
| L3 | 8 Dec 2026 | Include the microphone Tap test (true round trip)? | CLOSED 8 Dec (D1) |
| L4 | 8 Dec 2026 | Median / slowest 5% / worst over 50 hits, plus Copy report? | CLOSED 8 Dec (D1) |
| L5 | 8 Dec 2026 | Meter stays folded by default? | CLOSED 8 Dec (D1) |
| L6 | 8 Dec 2026 | Set target numbers after the baseline, not before? | CLOSED 8 Dec (D1) |
| L7 | 8 Dec 2026 | Baseline: my desktop self-check, plus a Copy report from your iPhone and laptop? | CLOSED 8 Dec (D1) |
