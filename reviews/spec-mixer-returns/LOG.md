# Decision log — Mixer returns

Newest at the bottom. Justin's words quoted exactly. Open questions stay open until he answers; silence is not approval.

| id | date | decision | Justin's words |
|---|---|---|---|
| S1 | 16 Dec 2026 | Idea raised and confirmed as a mixer job, not separate physical outputs. Audit by reading `main` at b678bf7; framework v1 written. Nothing built, no app file changed. One Claude session (claude-fable-5-2), self-check by reading. | "I think there should be mnixer channels for each effect so when they are used as send they can be controlled with master aux outputs" · "let's do the mixer as i think it would be useful for each effect to have it's on buss so to speak. again confirm this is logical and then let's add them, yes it's a mixer job not external" |
| D1 | 16 Dec 2026 | M1–M7 answered, all with the recommendation: M1 all seven effects get a return strip, in a Returns group with Daybreak Return (Main, Returns, Drums); M2 the Effects page Mix stays and the return fader comes after it at 0 dB; M3 no sends from the new returns in this build; M4 console solo behaviour; M5 phones use the same scrolling mixer with Returns after Main; M6 EXP 0.3.42 Returns, built now ahead of Release B, which becomes EXP 0.3.43 Input; M7 Effects on/off still silences all returns. Build approved. | "all yes" |
| R1 | 16 Dec 2026 | EXP 0.3.42 Returns built on `mixer-returns` by one Opus 5.5 agent (claude-opus-5-5), **self-check** only: seven effect return strips (fader, balance, mute, solo, meter, no sends) after each effect's Effects page Mix, in the live engine and the WAV export; console solo (M4); save, load, undo, Reset mixer; Main, Returns and Drums groups with a Returns button in the overview; Guide; version label. Tests r1 to r7 added. Report: `tests/reports/mixer-returns/BUILD-REPORT.md`. Not yet done: visual finish across the ten Looks, screenshots for Justin (rule 6), power measurement, independent check. Builder's decisions not covered by the spec are listed in the report for Justin (B1 to B5 below). | (build, no new words) |

## Open questions

| id | raised | question | status |
|---|---|---|---|
| M1 | 16 Dec 2026 | All seven effects get a return strip, in a Returns group with Daybreak Return (recommended), or only the true send effects? | ANSWERED 16 Dec (D1): yes, as recommended |
| M2 | 16 Dec 2026 | Keep the Effects page Mix and add the return fader after it at 0 dB (recommended), or one shared level? | ANSWERED 16 Dec (D1): yes, as recommended |
| M3 | 16 Dec 2026 | No sends from the new returns in this build (recommended)? | ANSWERED 16 Dec (D1): yes, as recommended |
| M4 | 16 Dec 2026 | Console solo behaviour (recommended)? | ANSWERED 16 Dec (D1): yes, as recommended |
| M5 | 16 Dec 2026 | Phones: same scrolling mixer with Returns after Main (recommended)? | ANSWERED 16 Dec (D1): yes, as recommended |
| M6 | 16 Dec 2026 | EXP 0.3.42 Returns, built now ahead of Release B, which becomes EXP 0.3.43 Input (recommended)? Changes A4 and A6 in the Audio & MIDI log. | ANSWERED 16 Dec (D1): yes, as recommended |
| M7 | 16 Dec 2026 | Effects on/off still silences all returns (recommended)? | ANSWERED 16 Dec (D1): yes, as recommended |
| B1 | 16 Dec 2026 | Builder's choice (R1): the new return strips' knob is labelled **Balance**, like Daybreak Return and the Drum Bus, because each carries a stereo signal. The spec said "pan". Keep Balance? | OPEN |
| B2 | 16 Dec 2026 | Builder's choice (R1): a **Returns** button was added to the mixer overview (between Performance and Drums), and "Daybreak" was taken off the Performance button. Keep? | OPEN |
| B3 | 16 Dec 2026 | Builder's choice (R1): soloing a return together with a pad lets the Sampler, Synth, Live Input and Daybreak Return be heard too, because a pad solo has only ever silenced other pads. Keep, or make a pad solo silence the other sources as well (a separate change)? | OPEN |
| B4 | 16 Dec 2026 | Found in R1, not changed (rule 4): Daybreak Return does not follow M4. Soloing any source silences it (it is not solo-safe), and soloing it cuts every source's sends to Daybreak, so it plays only what is already echoing. Change it to match the new returns? | OPEN |
| B5 | 16 Dec 2026 | Found in R1, not changed: on `main` some pads sound different live and in the WAV export (pad 3's handclap about 6 dB quieter live, pad 1's kick about 1 dB louder live in a one-bar test). Investigate as a separate fix? | OPEN |
