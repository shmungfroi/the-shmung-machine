# Regression results (check-run1)

- Commit tested: `fef64ca`
- Date: 2026-12-09 17:15 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **46 of 46 PASS**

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
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 19 saves while playing; control  cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 324/324 steps, 0 late, min slack 55.0 ms, 9 saves while playing; control  cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 17 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 310s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 50.9 ms; x4: 967/967 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 109.1 ms | 316s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 7 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 23s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 12s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 12s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 5s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 7s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 5s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 13s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 12s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 13s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 13s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.41 Bar | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 20s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 9s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 3s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 3s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 32s |
| a2.inside_the_echoes_shows_the_real_repeats | PASS | real repeats drawn and moving; Time 300 ms -> [0.302, 0.302, 0.312] s apart, 1200 ms -> [1.202, 1.205, 1.207]; second/first repeat height at Feedback 20% vs 80% = 0.37 vs 0.94; Hold sustained; no fragment lane at Character 0; not squashed; idle while hidden | 39s |
| a3.essentials_first_two_panels_fold_remembers | PASS | Daybreak Focus: 17 controls showing; Full Machine: 17 controls showing; 110 old ids present; all 59 controls reachable with the folds open; fold state survives reload; phone shows the same essentials with nothing off-screen | 6s |
| a4.auto_filter_is_one_unit_with_its_switch | PASS | 1280 px: switch + 8 controls in one box; 390 px: switch + 8 controls in one box | 3s |
| a7.character_stages_describe_only_the_fragments | PASS | 6 stage names kept; every description is about the fragments; none says darker, saturated or coloured echoes | 2s |
| q4.metronome_not_doubled_on_tempo_change | PASS | 30 clicks heard over 24 tempo changes (6 queued clicks cancelled); none doubled | 15s |
| i1.input_bar_on_top_full_width | PASS | 1366 px Focus: 1120 px wide, Echo starts 14 px below it; 1366 px Full Machine: 1318 px wide, Echo starts 14 px below it; 390 px Full Machine: 372 px wide, Echo starts 12 px below it; 390 px Focus: 370 px wide, Echo starts 12 px below it | 5s |
| i2.input_bar_closed_on_load_and_shows_the_glance | PASS | Focus: closed, shows status, meter, Enable input; Full Machine: closed, shows status, meter, Enable input; stays open across tabs and Focus/Full; nothing stored; closed again after reload | 4s |
| i3.input_bar_opens_down_pushing_the_page | PASS | 1366 px: Echo pushed down 124 px (panel 124 px), back on close; 390 px: Echo pushed down 408 px (panel 408 px), back on close | 4s |
| i4.every_input_control_once_inside_the_bar | PASS | 10 input ids each once, all in the bar, none left in Echo; Echo keeps Start delay, Clear echoes, Test sound, the Return meter and Return level; Guide reworded | 1s |
| i5.input_controls_work_from_the_bar | PASS | Enable input, device (3 fake inputs), channel, Monitor, trim, Refresh inputs and disconnect all work from the open bar; settings saved in the project file: {'monitor': True, 'inputTrimDb': -6, 'inputDeviceId': '3c2ef9395c6126fa63ef500857f72e11baf5ad25cbb3da82a9b9b6a6c864a840', 'inputChannel': '1'} | 3s |
| i6.input_meter_moves_and_rests_when_hidden | PASS | 1366 px: 6 levels closed, 5 open, still off screen and on another tab, moving again on return; 390 px: 8 levels closed, 3 open, still off screen and on another tab, moving again on return; scaleX, no CSS animation | 26s |
| i7.input_bar_keyboard_and_screen_reader | PASS | real button named 'Input' with aria-controls; Tab reaches it; Enter opens, Space closes (aria-expanded follows); Tab then goes daybreakMicBtn -> daybreakMonitor -> daybreakInputDevice | 3s |
| i8.input_refused_opens_the_bar_and_says_why | PASS | refused: bar opened, says 'Input permission was denied, the selected input is unavailable, or Chr…' (role=alert); retry allowed: reason cleared; later successes leave the bar closed | 4s |
| i9.show_all_controls_opens_the_input_bar | PASS | 1366 px Full Machine, 1366 px Focus, 390 px Full Machine: Show all controls opens both folds and the Input bar, all 7 input fields visible; Show essentials only leaves the bar open; a hand-opened fold does not open it; closed on a fresh load | 15s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks caused by a save | save steps while playing | longest save step | last change saved after Stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 181.32 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms | n/a |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 182.27 ms | 19 | 0 | 52494 | none | 0 | 38 | 1.1 ms | yes, within 1628 ms |
| control | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 226.07 ms | 0 | 0 | 0 | 72, 120, 86, 72, 53, 69, 54, 73, 57, 51, 61, 57, 53, 56, 75, 83 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 195.77 ms | 9 | 0 | 52494 | 51, 67, 50, 73, 93, 51, 51, 54, 72, 56, 63, 60, 51, 54 | 0 | 18 | 4 ms | yes, within 1599 ms |
| control | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 197.8 ms | 0 | 0 | 0 | 57, 52, 58, 59, 67, 61, 96, 56, 66, 54, 70, 83, 59, 54 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 186.38 ms | 17 | 0 | 52494 | 50, 54, 68, 50, 80, 85, 51, 61, 50, 51 | 0 | 34 | 5.1 ms | yes, within 1616 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 184.41 ms | 50.9 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 179.73 ms | 0 ms | 0 | 0 | 0 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 177.66 ms | 48.6 ms | 0 | 0 | 0 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 192.69 ms | 91.5 ms | 0 | 0 | 0 ms |
| 5 | x4 | 322 / 322 | 0 | 0 | 55.0 ms | 180.77 ms | 69.9 ms | 0 | 1 | 57.9 ms |
| 6 | x4 | 322 / 322 | 0 | 0 | 55.0 ms | 182.2 ms | 109.1 ms | 1 | 1 | 60.1 ms |
