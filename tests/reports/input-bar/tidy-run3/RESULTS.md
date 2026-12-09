# Regression results (tidy-run3)

- Commit tested: `e850b10`
- Date: 2026-12-09 23:21 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **51 of 51 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 4s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 5s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 10s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 11s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 9s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 11s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 8s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 11s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 19 saves while playing; control  cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 325/325 steps, 0 late, min slack 55.0 ms, 9 saves while playing; control  cpu x4: 324/324 steps, 0 late, min slack 43.39 ms, 0 saves while playing; autosave cpu x4: 325/325 steps, 0 late, min slack 41.68 ms, 9 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 322s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 66.7 ms; x4: 969/969 steps over 3 runs, 0 missed, 0 late, min slack 43.39 ms, worst timer gap 101 ms | 333s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 6 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 23s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 15s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 14s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 10s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 9s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 6s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 14s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 14s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 15s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 13s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.41.1 Bar tidy | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 21s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 10s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 4s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 4s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 32s |
| a2.inside_the_echoes_shows_the_real_repeats | PASS | real repeats drawn and moving; Time 300 ms -> [0.3, 0.305, 0.309] s apart, 1200 ms -> [1.202, 1.205, 1.209]; second/first repeat height at Feedback 20% vs 80% = 0.35 vs 1.0; Hold sustained; no fragment lane at Character 0; not squashed; idle while hidden | 40s |
| a3.essentials_first_two_panels_fold_remembers | PASS | Daybreak Focus: 17 controls showing; Full Machine: 17 controls showing; 110 old ids present; all 59 controls reachable with the folds open; fold state survives reload; phone shows the same essentials with nothing off-screen | 6s |
| a4.auto_filter_is_one_unit_with_its_switch | PASS | 1280 px: switch + 8 controls in one box; 390 px: switch + 8 controls in one box | 4s |
| a7.character_stages_describe_only_the_fragments | PASS | 6 stage names kept; every description is about the fragments; none says darker, saturated or coloured echoes | 3s |
| q4.metronome_not_doubled_on_tempo_change | PASS | 31 clicks heard over 24 tempo changes (5 queued clicks cancelled); none doubled | 16s |
| i1.input_bar_on_top_full_width | PASS | 1366 px Focus: 1120 px wide, Echo starts 14 px below it; 1366 px Full Machine: 1318 px wide, Echo starts 14 px below it; 390 px Full Machine: 372 px wide, Echo starts 12 px below it; 390 px Focus: 370 px wide, Echo starts 12 px below it | 6s |
| i2.input_bar_closed_on_load_and_shows_the_glance | PASS | Focus: closed, shows status, meter, Enable input; Full Machine: closed, shows status, meter, Enable input; stays open across tabs and Focus/Full; nothing stored; closed again after reload | 4s |
| i3.input_bar_opens_down_pushing_the_page | PASS | 1366 px: Echo pushed down 124 px (panel 124 px), back on close; 390 px: Echo pushed down 408 px (panel 408 px), back on close | 4s |
| i4.every_input_control_once_inside_the_bar | PASS | 10 input ids each once, all in the bar, none left in Echo; Echo keeps Start delay, Clear echoes, Test sound, the Return meter and Return level; Guide reworded | 1s |
| i5.input_controls_work_from_the_bar | PASS | Enable input, device (3 fake inputs), channel, Monitor, trim, Refresh inputs and disconnect all work from the open bar; settings saved in the project file: {'monitor': True, 'inputTrimDb': -6, 'inputDeviceId': '26b3404b46e411170fba868d8bd7d72d77c4f641f3df9ba358f111bee212e137', 'inputChannel': '1'} | 3s |
| i6.input_meter_moves_and_rests_when_hidden | PASS | 1366 px: 5 levels closed, 5 open, still off screen and on another tab, moving again on return; 390 px: 6 levels closed, 6 open, still off screen and on another tab, moving again on return; scaleX, no CSS animation | 26s |
| i7.input_bar_keyboard_and_screen_reader | PASS | real button named 'Input' with aria-controls; Tab reaches it; Enter opens, Space closes (aria-expanded follows); Tab then goes daybreakMicBtn -> daybreakMonitor -> daybreakInputDevice | 2s |
| i8.input_refused_opens_the_bar_and_says_why | PASS | refused: bar opened, says 'The microphone was not allowed, or the input could not be opened. Allo…' (role=alert); retry allowed: reason cleared; later successes leave the bar closed | 4s |
| i9.show_all_controls_opens_the_input_bar | PASS | 1366 px Full Machine, 1366 px Focus, 390 px Full Machine: Show all controls opens both folds and the Input bar, all 7 input fields visible; Show essentials only leaves the bar open; a hand-opened fold does not open it; closed on a fresh load | 14s |
| i10.echo_status_line_no_input_setup_refusal_in_bar_only | PASS | idle line: 'Start the delay when you want echoes. Input set-up is in the Input bar above.'; refused: reason in the bar only (once), Echo back to its idle line; 'Input active: …' and 'Input disconnected…' still reach Echo; a second kind of refusal also bar only | 4s |
| i11.guide_says_input_controls_are_in_the_input_bar | PASS | 6 Guide lines name an input control, all say 'Input bar' (Monitor, quick start, feedback fix and 'Input won't connect' included); none send students to Echo's More for input | 1s |
| i14.refusal_wording_and_screen_reader_markup | PASS | refusal: 'The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry.'; drop-down is a group named 'Input set-up'; 'Input level' is on a role=meter (0-100, values seen ['0', '60', '80']); status pill role=status, polite, not rewritten without a change | 7s |
| i12.trim_label_aligned_and_monitor_matches_fields_all_looks | PASS | 1366 px, 10 Looks (garden, studio, sky, neon, dark, storm, reggae, primary, swiss, regal): the three labels start within 0.0 px of each other; trim readout and knob level with the fields; Monitor's box has the fields' surface, edge and corner off, on and disabled (by style and by pixel); on differs from off; Monitor's words at least 9.6:1 | 12s |
| i13.resting_meter_track_reads_as_a_meter_all_looks | PASS | resting track against the bar, lowest of ten Looks closed and open plus the phone: 3.40:1 (regal), all 3:1 or better; Echo's Return meter untouched; level moves and shows in the track in all ten Looks (scaleX, no CSS animation, 4 px tall as before); 1366 px: 110 level readings and 36 screen updates in a second on screen; 0 updates scrolled off screen; 0 readings and 0 updates on another tab; working again on return; 390 px (Garden): track 3.68:1, level moves, 0 updates off screen, 0 readings on another tab | 51s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks caused by a save | save steps while playing | longest save step | last change saved after Stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 185.41 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms | n/a |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 180.09 ms | 19 | 0 | 52501 | none | 0 | 40 | 1.4 ms | yes, within 1636 ms |
| control | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 254.84 ms | 0 | 0 | 0 | 69, 91, 79, 91, 83, 61, 75, 73, 142, 103, 86, 82, 100, 53, 59, 78, 94, 95, 68, 52, 63, 84, 83, 68, 53, 51, 88, 54, 62, 93, 71, 56, 80, 60, 99, 54, 56, 86, 54, 50, 76, 69, 74, 51, 93, 90, 59, 55, 79, 72, 66, 84, 53, 62, 65, 73, 52, 63, 60, 70 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 325 / 325 | 0 | 0 | 0 | 55.0 ms | 293.5 ms | 9 | 0 | 52501 | 84, 67, 68, 107, 53, 59, 94, 68, 74, 89, 56, 66, 128, 64, 73, 73, 77, 88, 73, 98, 67, 70, 96, 50, 66, 52, 77, 58, 76, 50, 68, 76, 114, 67, 53, 122, 54, 57, 59, 55, 79, 68, 50, 55, 65, 51, 86, 56, 51, 54, 82, 53, 76, 87, 58, 52, 70, 51, 50, 54, 92, 54 | 0 | 19 | 3.4 ms | yes, within 1681 ms |
| control | x4 | 324 / 324 | 0 | 0 | 0 | 43.39 ms | 228.44 ms | 0 | 0 | 0 | 58, 80, 111, 129, 70, 66, 60, 50, 98, 51, 64, 103, 50, 57, 99, 53, 50, 65, 51, 91, 50, 86, 53, 78, 79, 86, 74, 69, 70, 70, 62, 85, 80, 53, 53, 73, 77, 111, 52, 50, 67, 81, 95, 59, 71, 96, 74, 79, 65, 76, 75, 85, 55, 62, 55, 76, 54, 53, 51 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 325 / 325 | 0 | 0 | 0 | 41.68 ms | 249.93 ms | 9 | 0 | 52501 | 78, 77, 101, 85, 63, 55, 54, 74, 63, 81, 56, 76, 68, 83, 76, 86, 78, 52, 52, 59, 83, 57, 87, 104, 52, 55, 51, 108, 58, 79, 78, 64, 89, 51, 54, 117, 59, 53, 52, 103, 52, 56, 56, 70, 158, 55, 51, 104, 51, 52, 99, 63, 51, 52, 50, 91, 59, 98, 52, 50, 84, 82, 86, 57, 64, 97, 70, 76, 68, 64, 51, 62, 71, 71, 51, 73, 64, 51, 68, 57 | 0 | 18 | 5.1 ms | yes, within 1660 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 185.09 ms | 55.8 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 179.21 ms | 51.3 ms | 0 | 0 | 0 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 181.56 ms | 66.7 ms | 0 | 0 | 0 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 179.61 ms | 96.9 ms | 0 | 2 | 57.5 ms |
| 5 | x4 | 323 / 323 | 0 | 0 | 43.39 ms | 184.32 ms | 75.3 ms | 0 | 1 | 50.5 ms |
| 6 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 179.57 ms | 101 ms | 1 | 4 | 80 ms |
