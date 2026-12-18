# Review queue

ChatGPT takes the **first** row whose status is WAITING FOR CHATGPT.
Status is always one of: **WAITING FOR CHATGPT** · **WAITING FOR CLAUDE** · **WAITING FOR JUSTIN**.

| item | folder | branch | status | next |
|---|---|---|---|---|
| Whole-machine review of function and efficacy (EXP 0.3.33 Looks) | reviews/spec-machine-review/ | main | WAITING FOR JUSTIN | EXP 0.3.41.1 Bar tidy live (13 Dec) on Netlify and GitHub Pages. Justin tests on iPhone and iPad |

## Done

| Review | Folder | Outcome |
|---|---|---|
| Controller auto-map (MPK49, Push 2) (asked 17 Dec 2026) | reviews/spec-controller-automap/ | LIVE as EXP 0.3.43 Controllers, pushed 18 Dec 2026 on Justin's "push to main". Independent check done (NOT READY, two Musts); fixes built; re-check and final full suite NOT run before the push. Open: S6, S8, C1, C3–C10, E3, P1, F1–F24 (see LOG). Plug-in and stand-alone HELD; 64-pad option next (reviews/spec-64-pads/) |
| Mixer returns: a strip for each effect's return (asked 16 Dec 2026) | reviews/spec-mixer-returns/ | LIVE as EXP 0.3.42 Returns, pushed 17 Dec 2026 on Justin's "Push". Independent check and re-check done (READY WITH SHOULDS). Open items carried in its LOG: G1–G3, B1–B3, N-2 to N-5, F2, F3, F5 |
