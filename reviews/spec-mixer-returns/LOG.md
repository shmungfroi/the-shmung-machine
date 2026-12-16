# Decision log — Mixer returns

Newest at the bottom. Justin's words quoted exactly. Open questions stay open until he answers; silence is not approval.

| id | date | decision | Justin's words |
|---|---|---|---|
| S1 | 16 Dec 2026 | Idea raised and confirmed as a mixer job, not separate physical outputs. Audit by reading `main` at b678bf7; framework v1 written. Nothing built, no app file changed. One Claude session (claude-fable-5-2), self-check by reading. | "I think there should be mnixer channels for each effect so when they are used as send they can be controlled with master aux outputs" · "let's do the mixer as i think it would be useful for each effect to have it's on buss so to speak. again confirm this is logical and then let's add them, yes it's a mixer job not external" |
| D1 | 16 Dec 2026 | M1–M7 answered, all with the recommendation: M1 all seven effects get a return strip, in a Returns group with Daybreak Return (Main, Returns, Drums); M2 the Effects page Mix stays and the return fader comes after it at 0 dB; M3 no sends from the new returns in this build; M4 console solo behaviour; M5 phones use the same scrolling mixer with Returns after Main; M6 EXP 0.3.42 Returns, built now ahead of Release B, which becomes EXP 0.3.43 Input; M7 Effects on/off still silences all returns. Build approved. | "all yes" |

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
