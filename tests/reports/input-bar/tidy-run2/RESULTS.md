# Regression results (tidy-run2)

- Commit tested: `8eaa9c5`
- Date: 2026-12-09 22:50 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **51 of 51 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 4s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 6s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 10s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 12s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 8s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 12s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 8s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 11s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 321/321 steps, 0 late, min slack 55.0 ms, 12 saves while playing; control  cpu x4: 326/326 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 324/324 steps, 0 late, min slack 55.0 ms, 10 saves while playing; control  cpu x4: 324/324 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 325/325 steps, 0 late, min slack 55.0 ms, 9 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 321s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 80.8 ms; x4: 969/969 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 123.9 ms | 333s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 7 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 23s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 15s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 14s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 9s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 9s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 6s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 15s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 14s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 14s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 13s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.41.1 Bar tidy | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 20s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 10s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 4s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 4s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 33s |
| a2.inside_the_echoes_shows_the_real_repeats | PASS | real repeats drawn and moving; Time 300 ms -> [0.3, 0.307, 0.309] s apart, 1200 ms -> [1.2, 1.205, 1.209]; second/first repeat height at Feedback 20% vs 80% = 0.41 vs 0.84; Hold sustained; no fragment lane at Character 0; not squashed; idle while hidden | 39s |
| a3.essentials_first_two_panels_fold_remembers | PASS | Daybreak Focus: 17 controls showing; Full Machine: 17 controls showing; 110 old ids present; all 59 controls reachable with the folds open; fold state survives reload; phone shows the same essentials with nothing off-screen | 7s |
| a4.auto_filter_is_one_unit_with_its_switch | PASS | 1280 px: switch + 8 controls in one box; 390 px: switch + 8 controls in one box | 4s |
| a7.character_stages_describe_only_the_fragments | PASS | 6 stage names kept; every description is about the fragments; none says darker, saturated or coloured echoes | 3s |
| q4.metronome_not_doubled_on_tempo_change | PASS | 31 clicks heard over 24 tempo changes (5 queued clicks cancelled); none doubled | 16s |
| i1.input_bar_on_top_full_width | PASS | 1366 px Focus: 1120 px wide, Echo starts 14 px below it; 1366 px Full Machine: 1318 px wide, Echo starts 14 px below it; 390 px Full Machine: 372 px wide, Echo starts 12 px below it; 390 px Focus: 370 px wide, Echo starts 12 px below it | 6s |
| i2.input_bar_closed_on_load_and_shows_the_glance | PASS | Focus: closed, shows status, meter, Enable input; Full Machine: closed, shows status, meter, Enable input; stays open across tabs and Focus/Full; nothing stored; closed again after reload | 4s |
| i3.input_bar_opens_down_pushing_the_page | PASS | 1366 px: Echo pushed down 124 px (panel 124 px), back on close; 390 px: Echo pushed down 408 px (panel 408 px), back on close | 5s |
| i4.every_input_control_once_inside_the_bar | PASS | 10 input ids each once, all in the bar, none left in Echo; Echo keeps Start delay, Clear echoes, Test sound, the Return meter and Return level; Guide reworded | 1s |
| i5.input_controls_work_from_the_bar | PASS | Enable input, device (3 fake inputs), channel, Monitor, trim, Refresh inputs and disconnect all work from the open bar; settings saved in the project file: {'monitor': True, 'inputTrimDb': -6, 'inputDeviceId': 'd91a2884e47b11fe1896ad7d0032f56fec5ee0fb613795e626ab0fe685246a85', 'inputChannel': '1'} | 3s |
| i6.input_meter_moves_and_rests_when_hidden | PASS | 1366 px: 6 levels closed, 2 open, still off screen and on another tab, moving again on return; 390 px: 5 levels closed, 4 open, still off screen and on another tab, moving again on return; scaleX, no CSS animation | 26s |
| i7.input_bar_keyboard_and_screen_reader | PASS | real button named 'Input' with aria-controls; Tab reaches it; Enter opens, Space closes (aria-expanded follows); Tab then goes daybreakMicBtn -> daybreakMonitor -> daybreakInputDevice | 2s |
| i8.input_refused_opens_the_bar_and_says_why | PASS | refused: bar opened, says 'The microphone was not allowed, or the input could not be opened. Allo…' (role=alert); retry allowed: reason cleared; later successes leave the bar closed | 4s |
| i9.show_all_controls_opens_the_input_bar | PASS | 1366 px Full Machine, 1366 px Focus, 390 px Full Machine: Show all controls opens both folds and the Input bar, all 7 input fields visible; Show essentials only leaves the bar open; a hand-opened fold does not open it; closed on a fresh load | 14s |
| i10.echo_status_line_no_input_setup_refusal_in_bar_only | PASS | idle line: 'Start the delay when you want echoes. Input set-up is in the Input bar above.'; refused: reason in the bar only (once), Echo back to its idle line; 'Input active: …' and 'Input disconnected…' still reach Echo; a second kind of refusal also bar only | 4s |
| i11.guide_says_input_controls_are_in_the_input_bar | PASS | 6 Guide lines name an input control, all say 'Input bar' (Monitor, quick start, feedback fix and 'Input won't connect' included); none send students to Echo's More for input | 1s |
| i14.refusal_wording_and_screen_reader_markup | PASS | refusal: 'The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry.'; drop-down is a group named 'Input set-up'; 'Input level' is on a role=meter (0-100, values seen ['0', '60', '70', '80', '90']); status pill role=status, polite, not rewritten without a change | 7s |
| i12.trim_label_aligned_and_monitor_matches_fields_all_looks | PASS | 1366 px, 10 Looks (garden, studio, sky, neon, dark, storm, reggae, primary, swiss, regal): the three labels start within 0.0 px of each other; trim readout and knob level with the fields; Monitor's box has the fields' surface, edge and corner off, on and disabled (by style and by pixel); on differs from off; Monitor's words at least 9.6:1 | 13s |
| i13.resting_meter_track_reads_as_a_meter_all_looks | PASS | resting track against the bar, lowest of ten Looks closed and open plus the phone: 3.40:1 (regal), all 3:1 or better; Echo's Return meter untouched; level moves and shows in the track in all ten Looks (scaleX, no CSS animation, 4 px tall as before); 1366 px: 112 level readings and 33 screen updates in a second on screen; 0 updates scrolled off screen; 0 readings and 0 updates on another tab; working again on return; 390 px (Garden): track 3.68:1, level moves, 0 updates off screen, 0 readings on another tab | 52s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks caused by a save | save steps while playing | longest save step | last change saved after Stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 185.68 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms | n/a |
| autosave | x1 | 321 / 321 | 0 | 0 | 0 | 55.0 ms | 188.84 ms | 12 | 0 | 52502 | none | 0 | 24 | 0.6 ms | yes, within 1697 ms |
| control | x4 | 326 / 326 | 0 | 0 | 0 | 55.0 ms | 284.07 ms | 0 | 0 | 0 | 64, 50, 54, 65, 107, 52, 61, 77, 72, 111, 63, 60, 60, 62, 50, 71, 53, 69, 76, 58, 50, 54, 87, 57, 70, 52, 100, 99, 51, 88, 117, 96, 97, 65, 88, 58, 53, 72, 76, 69, 57, 92, 78, 94, 63, 76, 50, 54, 90, 60, 65, 60, 59, 51, 83, 118, 53, 76, 65, 81, 83, 52, 90, 54, 51, 93, 60, 50, 110, 51, 50, 117, 51, 192, 93, 87, 74, 66, 55, 177, 81, 80, 70, 273, 125, 97, 65, 124, 58, 52, 61, 97, 59, 94, 55 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 264.86 ms | 10 | 0 | 52501 | 77, 71, 60, 51, 83, 52, 70, 66, 81, 60, 65, 60, 58, 54, 83, 86, 95, 111, 54, 90, 75, 54, 78, 53, 66, 60, 60, 50, 83, 56, 101, 120, 51, 75, 56, 66, 53, 52, 77, 73, 67, 52, 90, 61, 78, 103, 70, 81, 55, 65, 72, 96, 53, 54, 90, 63, 94, 51, 108, 50, 87, 58, 85, 52, 52, 147, 74, 93, 75, 91, 70, 102, 75, 158, 122, 76, 68, 63, 73, 135, 51, 74, 76, 90, 50, 72, 81, 68, 97, 61, 65, 54, 51, 92, 62, 79, 51 | 0 | 20 | 3.7 ms | yes, within 1709 ms |
| control | x4 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 281.9 ms | 0 | 0 | 0 | 82, 50, 53, 109, 111, 79, 51, 53, 95, 64, 51, 69, 75, 66, 103, 100, 53, 76, 81, 60, 51, 69, 70, 50, 64, 73, 65, 83, 59, 60, 81, 70, 81, 68, 61, 61, 65, 63, 55, 54, 72, 56, 57, 81, 53, 69, 70, 53, 52, 84, 64, 60, 77, 53, 85, 63, 77, 52, 51, 54, 131, 109, 83, 68, 91, 80, 76, 151, 95, 86, 123, 88, 65, 57, 68, 89, 54, 54, 114, 53, 97, 50, 51, 63, 114, 62, 93, 56, 58 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 325 / 325 | 0 | 0 | 0 | 55.0 ms | 256.02 ms | 9 | 0 | 52501 | 80, 57, 86, 101, 69, 80, 76, 58, 58, 58, 80, 55, 70, 75, 57, 56, 56, 86, 64, 74, 62, 64, 53, 55, 69, 58, 102, 145, 90, 60, 97, 75, 55, 91, 70, 75, 88, 72, 69, 85, 86, 63, 117, 69, 50, 52, 50, 99, 63, 103, 94, 101, 96, 52, 74, 76, 62, 59, 54, 100, 87, 90, 78, 62, 97, 83, 63, 69, 62, 50, 138, 53, 116, 59, 62, 95, 76, 55 | 0 | 18 | 6.8 ms | yes, within 1645 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 187.34 ms | 0 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 190.02 ms | 54.6 ms | 0 | 1 | 59.8 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 189.3 ms | 80.8 ms | 0 | 2 | 63.9 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 181.36 ms | 123.9 ms | 2 | 2 | 85.2 ms |
| 5 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 180.16 ms | 103.8 ms | 1 | 2 | 65.8 ms |
| 6 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 179.48 ms | 100.9 ms | 1 | 3 | 61.8 ms |
