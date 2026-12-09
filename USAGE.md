# Shmung Machine — build and usage log

What each batch cost, so the next one can be sized from real history (model-router skill, Justin 8 Dec 2026).
Read this at the start of any build session. Add a row when a batch is published or abandoned.

Numbers marked ~ are estimates. A whole session is metered, not each batch, so per-batch steps are shares of the session's
total. Agent tokens come from completion notices; "not recorded" means none was given.

## Size classes

| Class | Typical shape |
|---|---|
| S | one targeted fix, one test, one independent check |
| M | several fixes or one feature, a full test run, one check |
| L | a feature batch or visual redesign, with options or a design round |
| XL | a new engine, or a rebuild of how something core works |

## Builds

| Date | Version / batch | What | Size | Chat steps | Test runs | Independent checks (agent tokens) | Models | Outcome | Lesson |
|---|---|---|---|---|---|---|---|---|---|
| 7 Dec 2026 | 0.3.36 Daybreak | merge batch 2a onto the phone fix, renumber | S | ~25 | 1 full + ~10 targeted | none new (batch 2a's earlier check) | Opus | pushed | builds started from different bases need renumbering on merge |
| 7 Dec 2026 | 0.3.37 Daybreak | tempo-change flam fix | S | ~25 | 1 full + 8 targeted | Fable ~152k | Opus, Fable | pushed | |
| 7 Dec 2026 | 0.3.38 Daybreak | metronome double-click fix + new test | S | ~30 | 1 full + 11 targeted | Fable ~130k | Opus, Fable | pushed | |
| 7 Dec 2026 | Netlify linking | link site to repo, verify deploys | S | ~10 | — | — | Opus | done | give the user exact UI steps from the official docs first time |
| 7 Dec 2026 | 0.3.39 Bases | crown bases for nine Looks (first round rejected, 54 options, chosen set built) + echo picture move | L | ~70 | 1 full (one stopped) | Fable ~140k (one earlier check stopped, not recorded) | Opus, Fable | pushed | show options before building visual changes |
| 7 Dec 2026 | 0.3.40 Lighter | power fixes: recolour watcher, meters, phone picture rate; before/after measurement | M | ~45 | 1 full + 12 targeted + 4 measurement runs | Fable ~150k | Opus, Fable | pushed | |
| 8–9 Dec 2026 | 0.3.41 Bar | Input bar at the top of Daybreak: all input controls in one full-width bar, closed on load, opens down, in Focus and on phones; refused-mic opens it; Show all controls opens it; finish across ten Looks; tests i1–i9 | M (leaning L) | ~3 agent sessions (structure, finish, one stopped by a limit) | 1 full 45/45 (structure), 1 full 46/46 (finish) + targeted + a main-vs-bar behaviour comparison | none before publish (Justin said push; independent check still to do) | Opus (structure, ~235k agent tokens), Fable (finish, ~225k; a first Fable run stopped by its limit, not recorded) | pushed to main 9 Dec on Justin's word | split structure from visual finish when the design model hits its limit; watch shared visibility observers when moving meters apart |
| 8 Dec 2026 | 0.3.41 Meter (latency meter, step 1) | per-path latency meter, Copy report, Tap test; tests m1–m8 | M | ~1 agent session | targeted only (m1, m2, m6, m7, m8 pass; m3, m5 test bugs; m4 and full suite not run) | none | Opus (~198k agent tokens) | PAUSED on branch `latency-meter` at 6093724, not published | paused by Justin for the input bar; needs rebase and renumbering |

Session total, 7 Dec 2026 (one chat): 220 requests. About two thirds of usage was re-reading the same background each step,
about a quarter commands and files, under 3% the conversation itself.

## Next up

- **Latency meter (low-latency engine step 1)**: paused on branch `latency-meter` at 6093724 (EXP 0.3.41 Meter core built). To resume: rebase onto `main`, renumber to EXP 0.3.42 Meter (0.3.41 is now the Input bar), fix tests m3 and m5 (test bugs), run m4 and the full suite, write BUILD-REPORT, one independent check, then Justin's preview and "push". See `reviews/spec-latency-meter/` and `tests/reports/latency-meter/PAUSE-NOTE.md` on that branch.
- Then the rest of the low-latency engine: 2 audio-thread pad engine → 3 MIDI fast path → 4 synth and keys → 5 live input (steps 2–5 each in a fresh chat).

## Handover for the next chat

Live after the 9 Dec push: **EXP 0.3.41 Bar** on Netlify (main link) and GitHub Pages (backup); both update on every push to `main`.
**First job: the independent check of 0.3.41 Bar was NOT done before it was published** (Justin said "push" on 9 Dec after approving the preview; same pattern as D11 and D14). Run one fresh Fable agent on the published build against `reviews/spec-input-bar/framework-v1.md`; fix any Must.
Open items: B6 (should "Show essentials only" also close the Input bar? built as: leaves it as is; Justin hasn't answered); the Return level question (Q2 in `reviews/spec-machine-review/LOG.md`); Justin's iPhone test of 0.3.38–0.3.41; phones stay on the Garden Look only for now (Justin, 9 Dec: revisit once the laptop version is fully finished; this supersedes D7-5 until then); the a2 echo-picture test is known to be unreliable (fails ~1–2 in 6 on any build).
Noticed, not fixed (details in `tests/reports/input-bar/BUILD-REPORT.md`): status-pill contrast below 4.5:1 elsewhere in some Looks; Swiss main button 4.47:1 outside the bar; Echo's status line still talks about input controls now in the bar; `preview/` is still the 0.3.33 copy; one phone Focus screenshot showed Start delay and Clear echoes dimmed; the design checker's 2 FAILs (retired Garden coral `#c8473b`, one browser `confirm`); the metronome and MIDI observations in the meter pause note. GitHub now says the repo has moved to `shmungfroi/the-shmung-machine` (check that the GitHub Pages backup link and Netlify's repo link still work).
First message for a fresh chat: "Shmung Machine: read CLAUDE.md, REVIEWS.md, USAGE.md and the review LOGs, then run the independent check of 0.3.41 Bar." (After that: "resume the latency meter".)
