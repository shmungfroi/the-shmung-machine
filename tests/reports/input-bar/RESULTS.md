# Regression results (input-bar)

- Commit tested: `7cb3e9d`
- Date: 2026-12-08 07:54 AEDT
- Browser: Google Chrome for Testing 158.0.8127.88, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **45 of 45 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 3s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 5s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 10s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 10s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 9s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 11s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 8s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 11s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 322/322 steps, 0 late, min slack 52.1 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 19 saves while playing; control  cpu x4: 324/324 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 324/324 steps, 0 late, min slack 2.76 ms, 10 saves while playing; control  cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 324/324 steps, 0 late, min slack 55.0 ms, 10 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 316s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 51.6 ms; x4: 969/969 steps over 3 runs, 0 missed, 0 late, min slack 46.29 ms, worst timer gap 116.7 ms | 324s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 6 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 25s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 15s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 14s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 8s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 9s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 6s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 14s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 13s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 14s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 13s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.41 Bar | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 21s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 10s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 4s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 3s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 32s |
| a2.inside_the_echoes_shows_the_real_repeats | PASS | real repeats drawn and moving; Time 300 ms -> [0.305, 0.3, 0.312] s apart, 1200 ms -> [1.202, 1.205, 1.202]; second/first repeat height at Feedback 20% vs 80% = 0.39 vs 0.89; Hold sustained; no fragment lane at Character 0; not squashed; idle while hidden | 39s |
| a3.essentials_first_two_panels_fold_remembers | PASS | Daybreak Focus: 17 controls showing; Full Machine: 17 controls showing; 110 old ids present; all 59 controls reachable with the folds open; fold state survives reload; phone shows the same essentials with nothing off-screen | 7s |
| a4.auto_filter_is_one_unit_with_its_switch | PASS | 1280 px: switch + 8 controls in one box; 390 px: switch + 8 controls in one box | 4s |
| a7.character_stages_describe_only_the_fragments | PASS | 6 stage names kept; every description is about the fragments; none says darker, saturated or coloured echoes | 4s |
| q4.metronome_not_doubled_on_tempo_change | PASS | 31 clicks heard over 24 tempo changes (5 queued clicks cancelled); none doubled | 16s |
| i1.input_bar_on_top_full_width | PASS | 1366 px Focus: 1120 px wide, Echo starts 14 px below it; 1366 px Full Machine: 1318 px wide, Echo starts 14 px below it; 390 px Full Machine: 372 px wide, Echo starts 12 px below it; 390 px Focus: 370 px wide, Echo starts 12 px below it | 6s |
| i2.input_bar_closed_on_load_and_shows_the_glance | PASS | Focus: closed, shows status, meter, Enable input; Full Machine: closed, shows status, meter, Enable input; stays open across tabs and Focus/Full; nothing stored; closed again after reload | 4s |
| i3.input_bar_opens_down_pushing_the_page | PASS | 1366 px: Echo pushed down 175 px (panel 175 px), back on close; 390 px: Echo pushed down 399 px (panel 399 px), back on close | 5s |
| i4.every_input_control_once_inside_the_bar | PASS | 10 input ids each once, all in the bar, none left in Echo; Echo keeps Start delay, Clear echoes, Test sound, the Return meter and Return level; Guide reworded | 1s |
| i5.input_controls_work_from_the_bar | PASS | Enable input, device (3 fake inputs), channel, Monitor, trim, Refresh inputs and disconnect all work from the open bar; settings saved in the project file: {'monitor': True, 'inputTrimDb': -6, 'inputDeviceId': 'b6562ef846c5fa9227622617a0381e313706eb3c2658565ac2b318a0db13ebb5', 'inputChannel': '1'} | 3s |
| i6.input_meter_moves_and_rests_when_hidden | PASS | 1366 px: 4 levels closed, 5 open, still off screen and on another tab, moving again on return; 390 px: 6 levels closed, 4 open, still off screen and on another tab, moving again on return; scaleX, no CSS animation | 25s |
| i7.input_bar_keyboard_and_screen_reader | PASS | real button named 'Input' with aria-controls; Tab reaches it; Enter opens, Space closes (aria-expanded follows); Tab then goes daybreakMicBtn -> daybreakMonitor -> daybreakInputDevice | 2s |
| i8.input_refused_opens_the_bar_and_says_why | PASS | refused: bar opened, says 'Input permission was denied, the selected input is unavailable, or Chr…' (role=alert); retry allowed: reason cleared; later successes leave the bar closed | 4s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks caused by a save | save steps while playing | longest save step | last change saved after Stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 322 / 322 | 0 | 0 | 0 | 52.1 ms | 192.55 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms | n/a |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 187.43 ms | 19 | 0 | 52494 | none | 0 | 39 | 2.9 ms | yes, within 1644 ms |
| control | x4 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 232.61 ms | 0 | 0 | 0 | 51, 66, 52, 70, 95, 75, 70, 52, 80, 73, 91, 96, 60, 88, 90, 83, 80, 66, 82, 69, 76, 59, 73, 61, 54, 52, 59, 69, 54, 50, 57, 58, 50, 67, 55, 60, 51, 76, 63, 131, 57, 61, 50, 51 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 324 / 324 | 0 | 0 | 0 | 2.76 ms | 267.12 ms | 10 | 0 | 52494 | 53, 92, 62, 73, 62, 68, 57, 147, 66, 69, 50, 84, 106, 59, 62, 53, 100, 54, 52, 104, 88, 51, 52, 76, 52, 96, 51, 50, 95, 110, 79, 98, 64, 62, 74, 68, 81, 101, 63, 50, 56, 72, 65, 94, 59, 96, 77, 55, 89, 74, 57, 69, 50, 112, 101, 50, 118, 103 | 0 | 20 | 6.5 ms | yes, within 1635 ms |
| control | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 243.73 ms | 0 | 0 | 0 | 50, 70, 60, 100, 59, 100, 55, 50, 59, 53, 58, 60, 52, 88, 93, 76, 78, 91, 79, 56, 84, 55, 85, 53, 57, 52, 74, 69, 58, 66, 55, 67, 50, 51, 95, 56, 50, 61, 69, 63 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 249.95 ms | 10 | 0 | 52494 | 75, 72, 82, 51, 78, 77, 62, 54, 55, 81, 82, 62, 80, 57, 85, 50, 101, 82, 79, 68, 51, 52, 58, 51, 56, 64, 67, 64, 74, 51, 84, 73, 70, 82, 51, 60, 71, 66, 56, 92, 74, 67, 52, 53, 113, 58, 67, 55, 52, 58, 83, 68, 50, 107, 58, 76, 50, 55, 88, 80, 54, 89, 67, 50, 73 | 0 | 20 | 16.3 ms | yes, within 1691 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 182.85 ms | 0 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 190.52 ms | 51.6 ms | 0 | 0 | 0 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 190.82 ms | 0 ms | 0 | 0 | 0 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 46.29 ms | 180.84 ms | 102.9 ms | 1 | 3 | 53.5 ms |
| 5 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 177.27 ms | 116.7 ms | 3 | 6 | 74.5 ms |
| 6 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 178.83 ms | 108.7 ms | 1 | 1 | 59.8 ms |
