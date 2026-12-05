# Batch 1 regression results

- Commit tested: `7ddf3f8`
- Date: 2026-12-06 04:04 AEDT
- Browser: Google Chrome for Testing 158.0.8127.88, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **27 of 27 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 3s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 5s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 9s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 9s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 8s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 10s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 7s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 10s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 321/321 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 321/321 steps, 0 late, min slack 55.0 ms, 19 saves while playing; control  cpu x4: 322/322 steps, 0 late, min slack 15.32 ms, 0 saves while playing; autosave cpu x4: 322/322 steps, 0 late, min slack 26.04 ms, 11 saves while playing; control  cpu x4: 322/322 steps, 0 late, min slack 8.68 ms, 0 saves while playing; autosave cpu x4: 322/322 steps, 0 late, min slack 19.27 ms, 12 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 312s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 14s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 13s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 8s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 7s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 6s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 14s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 14s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 15s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 14s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 7s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.34 Corrections | 4s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 3s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 18s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 9s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 3s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks containing a save | save steps while playing | longest save step |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 321 / 321 | 0 | 0 | 0 | 55.0 ms | 80.09 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms |
| autosave | x1 | 321 / 321 | 0 | 0 | 0 | 55.0 ms | 87.39 ms | 19 | 0 | 52481 | none | 0 | 38 | 1.3 ms |
| control | x4 | 322 / 322 | 0 | 0 | 0 | 15.32 ms | 70.66 ms | 0 | 0 | 0 | 52, 54, 53, 50, 52, 63, 54, 51, 60, 51 | 0 | 0 | 0 ms |
| autosave | x4 | 322 / 322 | 0 | 0 | 0 | 26.04 ms | 75.29 ms | 11 | 0 | 52481 | 51, 52, 57, 62 | 0 | 22 | 3.1 ms |
| control | x4 | 322 / 322 | 0 | 0 | 0 | 8.68 ms | 76.38 ms | 0 | 0 | 0 | 57, 55, 74, 53 | 0 | 0 | 0 ms |
| autosave | x4 | 322 / 322 | 0 | 0 | 0 | 19.27 ms | 74.75 ms | 12 | 0 | 52481 | 51, 75, 51, 50 | 0 | 24 | 3.9 ms |
