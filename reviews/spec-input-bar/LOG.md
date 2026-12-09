# Decision log — Daybreak input bar

Newest at the bottom. Justin's words quoted exactly. Open questions stay open until he answers; silence is not approval.

| id | date | decision | Justin's words |
|---|---|---|---|
| I1 | 8 Dec 2026 | Change requested: the input controls go at the top of the essential controls, open down, screen wide; confirm and preview before building. | "one major ui issue i want to change first is the input controls. they should be at the top of essential controls and open down but be screen wide. confirm before anything and show a preview before building" |
| I2 | 8 Dec 2026 | Preview shown (mock-up, Garden Look only). Answers: all input controls move into the bar; opens down by pushing; closed by default; Return level stays in Echo's More; same bar on phones; meter build paused. | "1 yes. 2 yes. 3 closed. 4 yes. 5 yes. 6 pause the meter build until we update with this ui change." |
| S1 | 8 Dec 2026 | Framework v1 written (framework-v1.md). Nothing built. Waiting for B1–B3 and approval. | — |
| D1 | 8 Dec 2026 | B1–B3 answered yes (bar also in Focus mode; closed on every fresh load and remembered only within the visit; opens itself only if Enable input is refused or fails). Framework v1 approved; build starts as EXP 0.3.41 Bar on `input-bar`. | "b1 yes. b2 yes. b3 yes. go" |
| D2 | 8 Dec 2026 | Fable hit its usage limit (back 9 Dec 2pm Sydney); the Fable build agent stopped before changing any file. Justin asked whether Opus is as effective; told honestly there is no measured comparison, that Opus is proven on wiring and tests, untested on ten-Look visual finish. Chose a split: Opus builds the structure today (controls moved, layouts re-fitted, tests, suite; plain styling only); Fable does the visual finish for all ten Looks, the preview screenshots and the independent check after the reset. Nothing goes live before his preview and "push". | "ok go with your rec" |
| R1 | 8 Dec 2026 | EXP 0.3.41 Bar, structure only, built on `input-bar` by Opus (self-check): bar at top of Daybreak, all controls moved by id, Echo grids re-fitted, meters watched per box, Guide line updated. Suite 45/45 on 7cb3e9d (i1–i8 new; a3 lists corrected). Same 11-step input sequence matched `main` at every step. Not done: visual finish for ten Looks, all-Looks preview, independent check (Fable, after its 9 Dec 2pm reset); real iPhone, microphones, screen readers. Report: tests/reports/input-bar/BUILD-REPORT.md. Nothing on `main`. | — |
| D3 | 8 Dec 2026 | B5 answered: from the preview the bar is in the right place (below the title row, directly above Echo). Justin is pausing all work on this until Fable is available again (resets 9 Dec 2pm Sydney); he will come back to it. Nothing is to be started in the meantime: the visual finish, all-Looks preview and independent check wait for Fable. B4 stays open. | "according to the visual preview the input bar is in the right place. I'll get back to this because i don't want to work half cocked without fab;e" |
| D4 | 9 Dec 2026 | B4 answered yes (relayed to the finishing agent by the coordinating session, not seen first-hand by it): "Show all controls" now also opens the Input bar, through the bar's own button. "Show essentials only" closes the two More folds and leaves the bar as it is, so a bar he opened himself is never shut on him (simplest reading; say if it should close too). Opening a fold by hand does not open the bar. B2 unchanged: the bar is still closed on every fresh load, even when the folds are remembered open. Test i9 added; a3 no longer opens the bar by hand. Built on `input-bar` as its own commit. | "b4, yes" |
| R2 | 9 Dec 2026 | Visual finish and B4 built on `input-bar` by Fable (self-check). Bar finished in all ten Looks from their own colours: Echo's sibling, flat drop-down (Swiss grey fixed, it was in every Look), chevron beside the word, four Enable input states, all bar text 4.5:1 or better. Lead line reworded; unused input set-up rules removed. Suite 46/46 on b3a9519. Screenshots and contact sheet in tests/reports/input-bar/shots-final/. Phones always wear Garden, so the phone screenshots are the same in every Look. Not done: Justin's preview, independent check, real iPhone, microphones, screen readers, listening. Nothing on `main`. | — |

## Open questions

| id | raised | question | status |
|---|---|---|---|
| B1 | 8 Dec 2026 | Does the bar show in Focus mode too? | CLOSED 8 Dec (D1) |
| B2 | 8 Dec 2026 | Closed on every fresh load, remembered only within the visit? | CLOSED 8 Dec (D1) |
| B3 | 8 Dec 2026 | If Enable input is refused or fails, the bar opens itself to show why? | CLOSED 8 Dec (D1) |

| B4 | 8 Dec 2026 | "Show all controls" opens both More folds but no longer shows the input fields (they moved into the bar). Should it also open the bar? Recommended yes. | CLOSED 9 Dec (D4) |
| B5 | 8 Dec 2026 | The bar sits below the page title row (Daybreak Delay, Show all controls, Focus / Full Machine), directly above Echo. Right place, or above the title row? | CLOSED 8 Dec (D3) |
| B6 | 9 Dec 2026 | "Show essentials only" closes the two More folds but leaves the Input bar open (so a bar you opened yourself is never shut on you). Leave it, or should it close the bar too? Recommended: leave it. | OPEN |

## Where to restart (for a fresh chat)
- `input-bar` holds EXP 0.3.41 Bar: structure, visual finish for ten Looks and B4 (suite 46/46 on b3a9519). `main` is still EXP 0.3.40 Lighter (e8564fe). `latency-meter` is paused at 680a609 (needs rebasing onto the input bar and renumbering when it resumes).
- Next: (1) Justin's preview from tests/reports/input-bar/shots-final/ (start with CONTACT-SHEET.png); (2) his answer on B6; (3) one independent check by a fresh Fable agent; (4) his "push", then the USAGE.md row (drafts are in tests/reports/input-bar/BUILD-REPORT.md). Then resume the latency meter.
