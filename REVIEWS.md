# Review queue

ChatGPT takes the **first** row whose status is WAITING FOR CHATGPT.
Status is always one of: **WAITING FOR CHATGPT** · **WAITING FOR CLAUDE** · **WAITING FOR JUSTIN**.

| item | folder | branch | status | next |
|---|---|---|---|---|
| Whole-machine review of function and efficacy (EXP 0.3.33 Looks) | reviews/spec-machine-review/ | main | WAITING FOR JUSTIN | EXP 0.3.41.1 Bar tidy live (13 Dec) on Netlify and GitHub Pages. Justin tests on iPhone and iPad |
| Mixer returns: a strip for each effect's return (asked 16 Dec 2026) | reviews/spec-mixer-returns/ | mixer-returns | WAITING FOR JUSTIN | M1–M7 answered "all yes" 16 Dec. EXP 0.3.42 Returns built on the side branch (LOG R1, self-check); visual finish done (LOG R2, self-check; screenshots in `tests/reports/mixer-returns/shots/`); independent check done (LOG R3: one Must, M-1, fixed); Justin's answers D2 and D3; fixes S-1 to S-5 built (LOG R4, self-check; `tests/reports/mixer-returns/FINISH-REPORT.md`, last section; screenshots `shots/solo-*.png`); next: Justin looks at the screenshots, then one independent re-check of the fixes, then his "push"; questions B1–B5, F2, F3, F5 and G1–G3 open |

## Done

(none yet)
