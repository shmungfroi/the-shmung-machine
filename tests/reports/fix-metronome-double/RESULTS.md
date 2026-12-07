# Regression results (fix-metronome-double)

- Commit tested: `72d527e`
- Date: 2026-12-07 12:11 AEDT
- Browser: Google Chrome for Testing 158.0.8127.88, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **37 of 37 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 3s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 5s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 10s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 10s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 8s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 10s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 8s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 10s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 19 saves while playing; control  cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 324/324 steps, 0 late, min slack 55.0 ms, 13 saves while playing; control  cpu x4: 326/326 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 325/325 steps, 0 late, min slack 55.0 ms, 13 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 311s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 57.4 ms; x4: 969/969 steps over 3 runs, 0 missed, 0 late, min slack 46.29 ms, worst timer gap 119.1 ms | 323s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 7 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 22s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 14s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 15s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 8s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 9s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 6s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 14s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 13s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 14s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 13s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.38 Daybreak | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 19s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 9s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 3s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 3s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 31s |
| a2.inside_the_echoes_shows_the_real_repeats | PASS | real repeats drawn and moving; Time 300 ms -> [0.302, 0.305, 0.307] s apart, 1200 ms -> [1.2, 1.205, 1.209]; second/first repeat height at Feedback 20% vs 80% = 0.45 vs 0.89; Hold sustained; no fragment lane at Character 0; not squashed; idle while hidden | 38s |
| a3.essentials_first_two_panels_fold_remembers | PASS | Daybreak Focus: 18 controls showing; Full Machine: 18 controls showing; 110 old ids present; all 59 controls reachable with the folds open; fold state survives reload; phone shows the same essentials with nothing off-screen | 6s |
| a4.auto_filter_is_one_unit_with_its_switch | PASS | 1280 px: switch + 8 controls in one box; 390 px: switch + 8 controls in one box | 4s |
| a7.character_stages_describe_only_the_fragments | PASS | 6 stage names kept; every description is about the fragments; none says darker, saturated or coloured echoes | 3s |
| q4.metronome_not_doubled_on_tempo_change | PASS | 31 clicks heard over 24 tempo changes (5 queued clicks cancelled); none doubled | 15s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks caused by a save | save steps while playing | longest save step | last change saved after Stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 179.73 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms | n/a |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 181.45 ms | 19 | 0 | 52499 | none | 0 | 39 | 3.1 ms | yes, within 1615 ms |
| control | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 231.18 ms | 0 | 0 | 0 | 52, 55, 67, 59, 56, 50, 70, 59, 98, 60, 52, 54, 53, 60, 51, 61, 61, 63, 62, 113, 57, 74, 70, 69, 52, 69, 52, 107, 60, 57, 53, 59, 103, 62, 108, 62, 60, 130, 63, 57, 66, 58, 66, 116, 76, 59, 53, 89, 73, 62, 61, 69, 58, 68 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 213.25 ms | 13 | 0 | 52499 | 59, 70, 52, 51, 79, 68, 82, 76, 51, 57, 52, 56, 78, 51, 50, 71, 66, 50, 76, 85, 61, 76, 61, 50, 71, 50, 52, 55, 55, 62, 69, 54 | 0 | 26 | 2.3 ms | yes, within 1654 ms |
| control | x4 | 326 / 326 | 0 | 0 | 0 | 55.0 ms | 236.66 ms | 0 | 0 | 0 | 56, 57, 58, 59, 52, 57, 58, 87, 50, 111, 54, 91, 51, 56, 124, 72, 54, 84, 70, 83, 53, 51, 64, 73, 79, 54, 56, 57, 120, 69, 59, 58, 82, 94, 62, 60, 59, 53, 81, 54, 52, 56, 53, 80, 70, 73, 80, 142, 70, 52, 76, 147, 94, 80, 80, 56, 57 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 325 / 325 | 0 | 0 | 0 | 55.0 ms | 195.2 ms | 13 | 0 | 52499 | 54, 69, 90, 52, 54, 76, 66, 50, 52, 58, 62, 60, 53, 68, 67, 63, 59, 55, 82, 58, 55, 50, 60, 51, 70, 51, 65, 52, 141, 79, 59, 58 | 0 | 26 | 2.9 ms | yes, within 1660 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 178.37 ms | 0 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 181.04 ms | 57.4 ms | 0 | 0 | 0 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 186.9 ms | 53.7 ms | 0 | 1 | 55 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 52.1 ms | 183.84 ms | 112.1 ms | 2 | 3 | 74 ms |
| 5 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 176.84 ms | 100.7 ms | 1 | 1 | 58 ms |
| 6 | x4 | 323 / 323 | 0 | 0 | 46.29 ms | 185.54 ms | 119.1 ms | 5 | 2 | 69.6 ms |
