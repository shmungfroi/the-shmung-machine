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

## Build notes (6 Dec 2026, builder; for the independent check)
Choices the spec left open, made during the build. None changes what the acceptance tests ask.
1. **Sounds are stored once each (B3).** Saves on this device now keep each sound as its own record and point to it, so a save made while playing writes only notes and settings (about 50 KB) and never encodes or writes audio. Sounds are written only while stopped (shortly after a new sound arrives, and after every stop). Each save also writes a small list of the sounds it needs. Unused sounds are tidied away only when the app is open in just one tab, and a sound is kept while any save on the device still lists it (fix after the independent check: with two tabs open, saves were losing their sounds). Older saves, with the sound inside, still open. Project files you download are unchanged (sound inside).
2. **When the while-playing save happens (B3).** At the next loop boundary after the 30-second timer, then in small idle-time steps. During master recording (Record button) autosave still waits, as before.
3. **If a sound never got stored** (the tab died during the very first play, within 1.5 s of loading the sound), restoring keeps the notes and leaves that pad with whatever sound it has at the time; the toast says so.
4. **Velocity bands (B8).** MIDI velocity 1–57 → Soft, 58–101 → Medium, 102–127 → Hard. On-screen pads have no strength, so they still record Medium. Sampler and synth sequences have no levels, so B8 applies to drums.
5. **Nearest step (B7)** takes swing into account. A hit just before a step the sequencer hasn't queued yet is not replayed on that pass (no double hit at slow tempos).
6. **Student code (B5).** The save box has a "Student code" field (2–3 letters or numbers, upper-cased, kept for the browser tab's session) and a "Save name" field; the save is called "XY · name". The old "Save locally" / "Load local" buttons are removed; the last quick save, if any, appears in the list as "Earlier quick save".
7. **Save-project-file reminder (B6).** (Wording matches the existing "Save project file" button.) Shown on stop, or at a quiet moment (checked every 30 s, never while playing), once there have been 10 minutes of work since the last project-file download. "Not now" waits 15 minutes. Persistent storage is requested once, after the first successful save.
8. **Offline copy (B10).** Only this app's own old caches are cleared (other apps sharing the same web address keep theirs). Requests for `preview/` are left to the preview copy's own service worker.
9. **Choosing a save in the list, or typing in the save box, no longer counts as a change to the music** (it used to, which would have made B2's question appear when nothing had changed).
10. **Save as… while playing** saves the notes and settings straight away; any new sound is added when playback stops (it used to report a false failure).
11. **Hosts that redirect** (for example `/index.html` to `/`): the offline worker sends the browser on to the final address instead of failing.
