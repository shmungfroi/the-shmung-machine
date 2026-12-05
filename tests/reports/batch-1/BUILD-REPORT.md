# Batch 1 build report — EXP 0.3.34 Corrections

Branch `batch-1-corrections`. App commit first tested: `fe93248`; after the fixes below: `7ddf3f8` (27 of 27 PASS). Nothing has gone to `main`. `preview/` is untouched.
Built by one Claude builder agent (Opus). Every check below is a **self-check** by that builder: the suite was written and run by the same agent that built the fixes. The independent check (an agent that didn't build them) has **not** been run yet.

## Result: 22 of 22 automated tests PASS
Full table: `RESULTS.md`. Timing detail: `timing.json`. Run it again any time with `python3 tests/run.py` (about 10 minutes; `--quick` for a shorter timing test).

| item | what was fixed | result | the test that proves it |
|---|---|---|---|
| B1 | Notes recorded live (pads, MIDI, computer keys) and captured samples mark the project as changed | PASS | `b1.live_hits_mark_changed_and_space_stop_saves`: live MIDI hits only, space-bar stop → autosave holding the hits, "Restore it" offered after reload. `b1.audio_capture_marks_changed`: a captured sample arms the unsaved-work warning |
| B2 | Opening a save or a project file over unsaved work asks first, in the page | PASS | `b2.open_paths_ask_in_page`: the in-page box appears for an opened save and a project file; Cancel leaves the work exactly as it was; "Open it" opens; no browser pop-up ever appears. ("Load local" no longer exists, see B5) |
| B3 | Autosave keeps working while playing, never touching the sound; any stop saves | PASS (shipped as specified, **no fallback**) | `b3.timing_autosave_never_late_or_dropped` (see below), `b3.light_save_restores_with_sounds`, `b3.cold_start_light_save_keeps_kit`, and the space-bar stop in B1 |
| B4 | A failed save shows a calm in-page message with "Download project file" | PASS | `b4.failed_save_shown_in_page`: storage forced to fail → message appears, status line reads "Autosave failed: download your project file", the button downloads the project file |
| B5 | Student code on every save, same name asks before replacing, single slot retired | PASS | `b5.code_prefix_and_replace_confirm`: code box shown, a 1-character code refused, save called "XY · beat", code remembered, same name asks, Cancel keeps the old save, Replace replaces, "Save locally" gone. `b5.old_quick_save_joins_list`: an old quick save shows up as "★ Earlier quick save" |
| B6 | Persistent storage requested; gentle download reminder | PASS | `b6.persistent_storage_and_download_reminder`: request made after the first save; reminder appears on stop after 10 minutes of work, never while playing, "Not now" quiets it for 15 minutes, gone once the file is downloaded |
| B7 | Live hits land on the nearest step | PASS | `b7.live_hit_goes_to_nearest_step`: hit 60 ms early → that step (the old code put it a step early); 60 ms late → that step. `b7.early_hit_not_doubled`: at 40 BPM an early hit isn't heard twice |
| B8 | Live hits keep their strength | PASS | `b8.live_velocity_kept`: MIDI 30 → Soft, 80 → Medium, 127 → Hard. `b8.onscreen_pad_records_medium`: on-screen pads (no strength) still record Medium |
| B9 | One version label | PASS | `b9.one_version_label`: title, header, footer, page description, downloaded project file and offline cache name all say EXP 0.3.34 Corrections |
| B10 | Newest version when online, last good copy offline | PASS (desktop Chrome only) | `b10.newest_when_online_last_copy_offline`: a changed deploy is served on the next load; with the server switched off the app still opens; this app's old cache is cleared, another app's cache is left alone |
| B11 | Netlify linking | not mine | — |
| Smoke | Loads clean, every tab opens, pads play, sequencer plays and stops, save → reload → restore, project file round trip | PASS (6 tests) | `smoke.*` |

The tests were also run against the current live version (`main`): B7, B8 and B9 tests **fail** there, as they should, so they really do detect the problems.

## B3 in plain words: Justin's guarantee
- While playing, a save writes only notes and settings (about 50 KB), waits for the end of the loop, and runs in small idle-time steps. It never encodes or writes sound. Sounds are stored once each, only while stopped.
- The timing test plays a loop with a fake MIDI player hitting a pad every 0.7 s (Live Record on, so the project changes constantly), with autosave forced to run every **2 seconds** (15 times more often than normal), against identical runs with autosave switched off. It was run at normal speed and with the computer slowed **4×**.
- **Normal speed: zero late, zero missed steps (322 of 322), with 19 saves during 40 seconds of playing.** The longest save step took 1.2 ms; every hit was handed to the audio engine at least 52 ms ahead of time (55 ms without autosave).
- **4× slower computer** (two 40-second runs each way, in `timing.json`): without autosave 1 step missed out of 645; with autosave 2 missed out of 644; nothing late in either. An earlier identical run during the build gave 1 and 0. So the machine misses the odd step at 4× **with or without** autosave. Each miss lined up with a slow main-thread moment (50–90 ms), and **none had a save anywhere near it**: no save within the 250 ms before any missed step, and no slow moment contained a save. The longest save step at 4× was 8.1 ms (13 ms in the earlier run), against a safety margin of about 75 ms. So: zero late or missed hits attributable to saving, which is the spec's test. Honestly put, at 4× the machine itself is not miss-free, and that is not caused by saving.
- Fallback: **not used.**

## What I couldn't test
- **A real iPhone**, including the installed app offline (B10) and the save box with the iPhone keyboard. Tested only in desktop Chrome (headless) and a phone-sized window.
- **A real MIDI keyboard.** MIDI was a fake device sending real MIDI messages to the app.
- **Ears.** "Never colours a performance" was measured from scheduling times, not listened to. Audio ran on a headless Chrome's audio clock.
- **A real school laptop.** The 4× slowdown is Chrome's simulation.
- **Firefox and Safari.** Firefox may show its own "allow this site to store data" permission prompt the first time a save succeeds (that's the browser asking about persistent storage, not the app).
- Live recording into the Sampler and Synth targets wasn't covered by its own test (same code path as drums, run by MIDI tests in drum mode).

## Noticed, not changed (for the register or batch 2)
1. **The likely cause of the 4× misses:** live recording redraws the whole sequencer grid after each hit; at 4× slowdown some redraws take 50–90 ms. Likely, not proven.
2. "Delete" in Saves on this device still uses a browser pop-up (`confirm`). Out of batch 1's list.
3. Any click into a control, even one that changes nothing, still marks the project as changed (fixed only for the saves list and save box).
4. The downloaded project file is still named `other_voices_sound_lab.ovslab`, and the browser database is still called "OtherVoicesSoundLab" (left alone: renaming the database would lose everyone's saves).
5. The existing "Restore it" bar sits behind the tab bar on phones (the new boxes sit at the top on phones instead).
6. `preview/sw.js` (the old service worker, mirrored from `main`) deletes every cache on its web address, which would also clear this version's offline copy when someone opens the preview. It goes away when `preview/` is next mirrored from `main`.
7. Two tabs of the app open at once each keep their own list of saves (an older issue: a save made in one tab may not be listed in the other). The sound loss this caused is fixed (see below).
8. While the master Record button is recording, autosave still waits (unchanged).
9. With a very long loop (for example 32 bars at a slow tempo) saves while playing are a whole loop apart.
10. Loading a kit counts as work, so the next visit offers "Restore it" for it (older behaviour).

## Files
- App: `index.html`, `sw.js`
- Tests: `tests/run.py`, `tests/instrument.js` (test-only watcher, injected by the test browser, never part of the app)
- Reports: `tests/reports/batch-1/RESULTS.md`, `timing.json`, this file
- Docs kept in step: `reviews/spec-machine-review/BATCH-1-SPEC.md` (new "Build notes" section), `LOG.md` (row B1), `REVIEWS.md` (next step)

## Fixes after independent check (6 Dec 2026)
Independent check: `INDEPENDENT-CHECK.md` (commit 2b1c6f3). Fixed on this branch, corrections only. Suite re-run on `7ddf3f8`: **27 of 27 PASS** (`RESULTS.md`). These are self-checks again: nobody independent has re-checked them yet.

| finding | fix | test |
|---|---|---|
| Must 1: two tabs open → saves lost all their sounds | Every save now writes a small list of the sounds it needs. Unused sounds are tidied away only when the app is open in just one tab, and a sound is kept while any save on the device lists it. | `fix.two_tabs_keep_sounds` (two tabs, one browser profile, open from the start, the checker's steps). It **fails on the build before the fix** and passes now. |
| Should 1: "Save as…" while playing falsely said "Save failed" | While playing it saves the notes and settings straight away and says "Its new sounds are stored when you stop". The sounds are added at the stop. | `fix.save_as_while_playing_not_a_failure`: save made, no failure message, opens after stop with 16 of 16 sounds |
| Should 2: phone fields 12 px | Now 16 px, so iPhone shouldn't zoom in (not checked on a real iPhone) | `fix.phone_save_box` |
| Should 3: Cancel on its own line on phones | Save and Cancel share one row under the fields | `fix.phone_save_box` (screenshot `phone-save-box-after-fix.png`) |
| Should 4: "Download project file" vs the "Save project file" button | Everything now says "Save project file", like the button | `fix.one_wording_for_project_file` |
| Should 5: page failed when the host redirects `/index.html` | **This was new in this batch** (the new offline worker). The worker now sends the browser on to the final address, and stored copies no longer carry the redirect. | `fix.host_redirecting_index_html`. It **fails on the build before the fix** and passes now. Not checked on Netlify itself. |

**B3 timing during the fixes:** after the Must fix, one full run's 4× timing test failed. Autosave runs missed 8 steps against 3 for the control runs, and one miss had a save 0.2 s before it. A repeat of 4 runs each way showed autosave 4 misses and control 0. So I cut the work a save does while playing: one storage step instead of several, old autosaves tidied after stop rather than during play, and the saves list left to refresh on its own timer. After that, 4 more runs each way at 4× gave autosave 1 miss (no save near it) and control 0. The final full suite run had **zero misses and zero late hits in all six runs**, 1× and 4×, with the longest save step 3.9 ms. Honestly put: at 4× the odd step can still be missed, with or without autosave. The evidence no longer points to saving, but it comes from simulation and statistics, not from listening on a real school laptop.

Still not tested: a real iPhone, real MIDI, listening, Netlify's own redirect behaviour.
