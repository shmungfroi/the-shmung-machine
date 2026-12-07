# Decision log — Daybreak input bar

Newest at the bottom. Justin's words quoted exactly. Open questions stay open until he answers; silence is not approval.

| id | date | decision | Justin's words |
|---|---|---|---|
| I1 | 8 Dec 2026 | Change requested: the input controls go at the top of the essential controls, open down, screen wide; confirm and preview before building. | "one major ui issue i want to change first is the input controls. they should be at the top of essential controls and open down but be screen wide. confirm before anything and show a preview before building" |
| I2 | 8 Dec 2026 | Preview shown (mock-up, Garden Look only). Answers: all input controls move into the bar; opens down by pushing; closed by default; Return level stays in Echo's More; same bar on phones; meter build paused. | "1 yes. 2 yes. 3 closed. 4 yes. 5 yes. 6 pause the meter build until we update with this ui change." |
| S1 | 8 Dec 2026 | Framework v1 written (framework-v1.md). Nothing built. Waiting for B1–B3 and approval. | — |
| D1 | 8 Dec 2026 | B1–B3 answered yes (bar also in Focus mode; closed on every fresh load and remembered only within the visit; opens itself only if Enable input is refused or fails). Framework v1 approved; build starts as EXP 0.3.41 Bar on `input-bar`. | "b1 yes. b2 yes. b3 yes. go" |
| D2 | 8 Dec 2026 | Fable hit its usage limit (back 9 Dec 2pm Sydney); the Fable build agent stopped before changing any file. Justin asked whether Opus is as effective; told honestly there is no measured comparison, that Opus is proven on wiring and tests, untested on ten-Look visual finish. Chose a split: Opus builds the structure today (controls moved, layouts re-fitted, tests, suite; plain styling only); Fable does the visual finish for all ten Looks, the preview screenshots and the independent check after the reset. Nothing goes live before his preview and "push". | "ok go with your rec" |

## Open questions

| id | raised | question | status |
|---|---|---|---|
| B1 | 8 Dec 2026 | Does the bar show in Focus mode too? | CLOSED 8 Dec (D1) |
| B2 | 8 Dec 2026 | Closed on every fresh load, remembered only within the visit? | CLOSED 8 Dec (D1) |
| B3 | 8 Dec 2026 | If Enable input is refused or fails, the bar opens itself to show why? | CLOSED 8 Dec (D1) |
