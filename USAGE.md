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

Session total, 7 Dec 2026 (one chat): 220 requests. About two thirds of usage was re-reading the same background each step,
about a quarter commands and files, under 3% the conversation itself.

## Next up

- **Low-latency engine** (XL): 1 latency meter → 2 audio-thread pad engine → 3 MIDI fast path → 4 synth and keys → 5 live input.
  Do step 1 as its own S/M batch first; steps 2–5 after a reset, each in a fresh chat.

## Handover for the next chat

Live: EXP 0.3.40 Lighter on Netlify (main link) and GitHub Pages (backup); both update on every push to `main`.
No unpublished work on side branches. Open items: Justin's iPhone test of 0.3.38–0.3.40; the Return level question (Q2 in
`reviews/spec-machine-review/LOG.md`); the a2 echo-picture test is known to be unreliable (fails ~1–2 in 6 on any build).
First message for a fresh chat: "Shmung Machine: read CLAUDE.md, REVIEWS.md, USAGE.md and the review LOG, then write the
framework for the latency meter (step 1 of the low-latency engine)."
