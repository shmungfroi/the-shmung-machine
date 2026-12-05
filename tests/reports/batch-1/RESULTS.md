# Batch 1 regression results

- Commit tested: `fe93248`
- Date: 2026-12-06 02:26 AEDT
- Browser: Google Chrome for Testing 158.0.8127.88, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **22 of 22 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 3s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 5s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 10s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 10s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 8s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 11s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 7s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 10s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 321/321 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 52.1 ms, 19 saves while playing; control  cpu x4: 322/322 steps, 0 late, min slack 18.28 ms, 0 saves while playing; autosave cpu x4: 322/322 steps, 0 late, min slack 27.66 ms, 18 saves while playing; control  cpu x4: 322/323 steps, 0 late, min slack 10.25 ms, 0 saves while playing; autosave cpu x4: 320/322 steps, 0 late, min slack 39.12 ms, 15 saves while playing; x4 totals: control 1 missed/late, autosave 2 missed/late, none near a save | 311s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 13s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 12s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: download your project file'; download works | 5s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 8s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 6s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 14s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 14s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 15s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 14s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.34 Corrections | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks containing a save | save steps while playing | longest save step |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 321 / 321 | 0 | 0 | 0 | 55.0 ms | 85.16 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 52.1 ms | 94.66 ms | 19 | 0 | 52481 | none | 0 | 78 | 1.2 ms |
| control | x4 | 322 / 322 | 0 | 0 | 0 | 18.28 ms | 77.55 ms | 0 | 0 | 0 | 52, 51, 51 | 0 | 0 | 0 ms |
| autosave | x4 | 322 / 322 | 0 | 0 | 0 | 27.66 ms | 83.57 ms | 18 | 0 | 52481 | 69 | 0 | 72 | 6.1 ms |
| control | x4 | 322 / 323 | 1 | 0 | 0 | 10.25 ms | 73.91 ms | 0 | 0 | 0 | 51, 50, 62, 53, 82, 52, 52, 55, 57, 52, 58 | 0 | 0 | 0 ms |
| autosave | x4 | 320 / 322 | 2 | 0 | 0 | 39.12 ms | 81.25 ms | 15 | 0 | 52481 | 58, 51, 79 | 0 | 60 | 8.1 ms |
