# Batch 1 — corrections (approved spec)

Approved: Justin, 6 Dec 2026: "register approved, go middle path and include newest when online, use netlify". Source: REVIEW-1-register.md (batch 1) and LOG.md D7–D8.
Version after this batch: **EXP 0.3.34 Corrections**. Branch: `batch-1-corrections`. Nothing goes to `main` without Justin's "push".

Rules for the builder: corrections only. No visual redesign, no new features beyond what is listed. Anything else noticed goes in the build report, not the code. Plain-language report.

| id | correction | acceptance test (must PASS) |
|---|---|---|
| B1 (C1, F7.17) | Notes recorded live from pads, MIDI or computer keys, and audio captures, mark the project as changed (so autosave and the unsaved-changes warning see them). | Record live hits during playback → project is marked changed. |
| B2 (C2) | Opening a named save, a project file or "Load local" over unsaved work asks first, using an in-page "Are you sure?" box (never a browser pop-up). | With unsaved changes, each open path shows the in-page box; Cancel leaves the work untouched. |
| B3 (F7.3, D7-3) | Autosave also protects work made while playing, and a space-bar stop triggers the save-after-stop. **Guarantee (Justin): it must never interrupt or colour a performance.** While playing, save only the light parts (notes, settings) and only at a loop boundary, in small idle-time chunks; heavy audio is saved after stop. If this can't be shown to cause zero late or dropped hits, ship instead a clear "unsaved changes" light and keep saving after stop only. | Timing test with playback running across autosaves (including a 4× CPU-slowdown run): zero late or dropped scheduled hits attributable to saving. Space-bar stop → save happens. |
| B4 (F7.4) | A failed save or autosave is shown to the student in the page (calm, clear message with "Download project file" as the way out), not only in the developer console. | Force a storage failure → visible message appears. |
| B5 (F9.5, D7-4) | Saving under a name that already exists asks before replacing. The single "Save locally" slot is retired (or becomes a named save). Save names start with a student code prompt (2–3 characters, e.g. XY), remembered for the session; the app never asks for a name. | Same-name save → in-page confirm. Save dialog shows the code prefix. No single shared slot remains. |
| B6 (F7.9, F9.6, D7-4) | Ask the browser to keep the app's storage (persistent storage). Make "Download project file" an obvious end-of-session step (a gentle reminder after a long session or on stop, not nagging). | Persistent-storage request is made; reminder appears in the agreed situations and can be dismissed. |
| B7 (F2.1 correction part) | Live-recorded hits go to the **nearest** step, not the step before. (Full malleable quantise is batch 2.) | A hit just before a step lands on that step, not the previous one. |
| B8 (F1.6, F3.12) | Live-recorded hits keep their strength (velocity), mapped to the sequencer's existing levels. | Soft and hard live hits are stored at different levels. |
| B9 (F7.14, F7.15, F10.10) | One version label everywhere: title, header, footer, page description, exported project files → "EXP 0.3.34 Corrections". | Every version string in the app reads the same. |
| B10 (Q6, D8) | "Newest when online" offline copy: the service worker fetches the newest version first whenever online and falls back to the last good copy only when offline. Old caches from other versions are cleared. Works for the installed app on iPhone. | Online: a new deploy is served on the next load. Offline (simulated): the app still opens. |
| B11 (F10.5, D8) | Netlify linked to the repo so `main` deploys automatically and side branches get preview links. Done by Claude in Netlify, not in the app code. `netlify.toml` stays as is. | Netlify serves the same version as `main`; a branch preview link exists for this branch. |

## Regression suite
Kept in `tests/` (self-contained, re-runnable by a fresh session, results recorded against the commit). It covers B1–B10 plus a smoke check: the app loads with no console errors, every tab opens, pads trigger, the sequencer plays and stops, and a project saves, reloads and round-trips through a downloaded file.
