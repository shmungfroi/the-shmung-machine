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
| 17 Dec 2026 | 0.3.42 Returns | a return strip in the mixer for each of the seven effects (fader, balance, mute, solo, meter), a Returns group that folds, a solo notice, the Guide; 10 new tests incl. a 12-variation same-sound test pinned to the last release | L | ~40 in a long shared chat (delegating and reporting only) | 4 full runs (61, 61, 64, 64) plus targeted r-test runs | 1 independent check ~321k + re-check of fixes (~406k running total), same Fable agent | Opus build (~270k), Fable finish (~245k, then ~356k running total for the fixes), Fable check; small fixes in the main chat on Fable | pushed to main 17 Dec on Justin's "Push" | the builder's own test had been written to expect the one behaviour that broke "same sound": have the checker write the same-sound probe, not the builder |
| 7 Dec 2026 | 0.3.36 Daybreak | merge batch 2a onto the phone fix, renumber | S | ~25 | 1 full + ~10 targeted | none new (batch 2a's earlier check) | Opus | pushed | builds started from different bases need renumbering on merge |
| 7 Dec 2026 | 0.3.37 Daybreak | tempo-change flam fix | S | ~25 | 1 full + 8 targeted | Fable ~152k | Opus, Fable | pushed | |
| 7 Dec 2026 | 0.3.38 Daybreak | metronome double-click fix + new test | S | ~30 | 1 full + 11 targeted | Fable ~130k | Opus, Fable | pushed | |
| 7 Dec 2026 | Netlify linking | link site to repo, verify deploys | S | ~10 | — | — | Opus | done | give the user exact UI steps from the official docs first time |
| 7 Dec 2026 | 0.3.39 Bases | crown bases for nine Looks (first round rejected, 54 options, chosen set built) + echo picture move | L | ~70 | 1 full (one stopped) | Fable ~140k (one earlier check stopped, not recorded) | Opus, Fable | pushed | show options before building visual changes |
| 7 Dec 2026 | 0.3.40 Lighter | power fixes: recolour watcher, meters, phone picture rate; before/after measurement | M | ~45 | 1 full + 12 targeted + 4 measurement runs | Fable ~150k | Opus, Fable | pushed | |
| 8–9 Dec 2026 | 0.3.41 Bar | Input bar at the top of Daybreak: all input controls in one full-width bar, closed on load, opens down, in Focus and on phones; refused-mic opens it; Show all controls opens it; finish across ten Looks; tests i1–i9 | M (leaning L) | ~3 agent sessions (structure, finish, one stopped by a limit) | 1 full 45/45 (structure), 1 full 46/46 (finish) + targeted + a main-vs-bar behaviour comparison | none before publish (Justin said push; independent check still to do) | Opus (structure, ~235k agent tokens), Fable (finish, ~225k; a first Fable run stopped by its limit, not recorded) | pushed to main 9 Dec on Justin's word | split structure from visual finish when the design model hits its limit; watch shared visibility observers when moving meters apart |
| 9–13 Dec 2026 | 0.3.41.1 Bar tidy | everything the independent check of 0.3.41 Bar found: Echo's idle line and refusal shown once (bar only), Guide lines, refusal and no-microphone wording, Input and Echo Return meter screen-reader markup, status pill, resting meter outline in ten Looks, trim label, Monitor box, stale-Echo-line fix, phone Focus title back where it was, review docs pointed at Netlify | M (leaning L) | 3 Opus builds (words and markup; Return meter and docs; wording and stale line), 2 Fable builds (visual finish; header, interrupted by a server stop and resumed) | full suite grew 46 → 54 (new i10-i16 plus i10b); 20- to 50-step input sequence against `main` each time | 3 independent checks, all Fable: 0.3.41 Bar (~325k agent tokens), the tidy to part 3 (~335k), parts 4-5 plus regression (~319k) | Opus (~182k, ~164k, ~146k), Fable (~277k, ~247k plus a first header run stopped by a server restart, not recorded) | pushed to main 13 Dec on Justin's word (given 10 Dec, re-confirmed 13 Dec) | ask agents for a work-in-progress commit at every milestone: a server stop lost 29 minutes of header work that was only on disk; a longer version label can nudge layouts, so check the header at tablet widths when a label grows |
| 8 Dec 2026 | 0.3.41 Meter (latency meter, step 1) | per-path latency meter, Copy report, Tap test; tests m1–m8 | M | ~1 agent session | targeted only (m1, m2, m6, m7, m8 pass; m3, m5 test bugs; m4 and full suite not run) | none | Opus (~198k agent tokens) | PAUSED on branch `latency-meter` at 6093724, not published | paused by Justin for the input bar; needs rebase and renumbering |

Session total, 7 Dec 2026 (one chat): 220 requests. About two thirds of usage was re-reading the same background each step,
about a quarter commands and files, under 3% the conversation itself.

## Next up

- **Latency meter (low-latency engine step 1)**: paused on branch `latency-meter` at 6093724 (EXP 0.3.41 Meter core built). To resume: rebase onto `main`, renumber to EXP 0.3.42 Meter (0.3.41 is now the Input bar), fix tests m3 and m5 (test bugs), run m4 and the full suite, write BUILD-REPORT, one independent check, then Justin's preview and "push". See `reviews/spec-latency-meter/` and `tests/reports/latency-meter/PAUSE-NOTE.md` on that branch.
- Then the rest of the low-latency engine: 2 audio-thread pad engine → 3 MIDI fast path → 4 synth and keys → 5 live input (steps 2–5 each in a fresh chat).

## Handover for the next chat

Live after the 13 Dec push: **EXP 0.3.41.1 Bar tidy** on Netlify (main link) and GitHub Pages (identical backup); both update on every push to `main`. The independent check of 0.3.41 Bar and of the tidy are done (reports in `tests/reports/input-bar/`).
Open items: C15b (tablet top bar about 12 px taller in Full Machine at 761-965 px: leave and tidy the tablet bar as its own job later, shorter label, or ellipsis; Justin chose "later"); E1 (Should: Echo's line can stay on "Requesting…" after a refusal if a pad or Sampler Record overlaps the Connecting state); the Return level question (Q2 in `reviews/spec-machine-review/LOG.md`); Justin's iPhone and iPad test of 0.3.38–0.3.41.1 and a look at a real 125% laptop (the thin meter outline softens at 110% and 125% display scale in the test browser); pasting the updated `reviews/CHATGPT-PROJECT-INSTRUCTIONS.md` into ChatGPT's project; phones stay on the Garden Look only for now (revisit once the laptop version is fully finished).
Noticed, not fixed: the pad editor's recording hint still says "HTTPS or localhost"; the button says "Permission blocked" when the browser has no microphone support; status-pill contrast below 4.5:1 elsewhere in some Looks; Swiss main button 4.47:1 outside the bar; `preview/` is still the 0.3.33 copy; the design checker's 2 FAILs (retired Garden coral `#c8473b`, one browser `confirm`); the metronome and MIDI observations in the meter pause note; the two ChatGPT briefs still say "EXP 0.3.33 Looks" and "1.35 MB"; two tests are unreliable on a busy machine (a2, and `b3.cold_start_light_save_keeps_kit`).
First message for a fresh chat: "Shmung Machine: read CLAUDE.md, REVIEWS.md, USAGE.md and the review LOGs, then resume the latency meter."

Live after the 18 Dec push: **EXP 0.3.43 Controllers** on Netlify (main link) and GitHub Pages (backup). Push 2 and MPK49 auto-mapped, MIDI manager for several controllers, Learn, Panic, pick-up knobs. Pushed on "push to main" without the independent re-check of the fixes or the final full suite; open items in `reviews/spec-controller-automap/LOG.md` (D7). Branch preview for `controllers` is switched on in Netlify (controllers--the-shmung-machine.netlify.app).
