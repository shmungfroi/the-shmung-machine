# Regression results (mixer-returns)

- Commit tested: `6b562f1`
- Date: 2026-12-16 23:00 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **59 of 61 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 4s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 6s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 9s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 10s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 8s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 11s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 8s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 10s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 19 saves while playing; control  cpu x4: 326/326 steps, 0 late, min slack 25.7 ms, 0 saves while playing; autosave cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 9 saves while playing; control  cpu x4: 324/324 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 327/327 steps, 0 late, min slack 55.0 ms, 10 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 318s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | FAIL | x4: 1 missed / 0 late (of 327) | 333s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 7 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 25s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 14s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 14s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 9s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 11s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 7s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 16s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 14s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 15s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 14s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 7s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.42 Returns | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 5s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 21s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 9s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 4s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 3s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 33s |
| a2.inside_the_echoes_shows_the_real_repeats | PASS | real repeats drawn and moving; Time 300 ms -> [0.302, 0.302, 0.309] s apart, 1200 ms -> [1.205, 1.202, 1.207]; second/first repeat height at Feedback 20% vs 80% = 0.39 vs 0.84; Hold sustained; no fragment lane at Character 0; not squashed; idle while hidden | 38s |
| a3.essentials_first_two_panels_fold_remembers | PASS | Daybreak Focus: 17 controls showing; Full Machine: 17 controls showing; 110 old ids present; all 59 controls reachable with the folds open; fold state survives reload; phone shows the same essentials with nothing off-screen | 6s |
| a4.auto_filter_is_one_unit_with_its_switch | PASS | 1280 px: switch + 8 controls in one box; 390 px: switch + 8 controls in one box | 4s |
| a7.character_stages_describe_only_the_fragments | PASS | 6 stage names kept; every description is about the fragments; none says darker, saturated or coloured echoes | 4s |
| q4.metronome_not_doubled_on_tempo_change | PASS | 31 clicks heard over 24 tempo changes (5 queued clicks cancelled); none doubled | 15s |
| i1.input_bar_on_top_full_width | PASS | 1366 px Focus: 1120 px wide, Echo starts 14 px below it; 1366 px Full Machine: 1318 px wide, Echo starts 14 px below it; 390 px Full Machine: 372 px wide, Echo starts 12 px below it; 390 px Focus: 370 px wide, Echo starts 12 px below it | 6s |
| i2.input_bar_closed_on_load_and_shows_the_glance | PASS | Focus: closed, shows status, meter, Enable input; Full Machine: closed, shows status, meter, Enable input; stays open across tabs and Focus/Full; nothing stored; closed again after reload | 4s |
| i3.input_bar_opens_down_pushing_the_page | PASS | 1366 px: Echo pushed down 124 px (panel 124 px), back on close; 390 px: Echo pushed down 408 px (panel 408 px), back on close | 4s |
| i4.every_input_control_once_inside_the_bar | PASS | 10 input ids each once, all in the bar, none left in Echo; Echo keeps Start delay, Clear echoes, Test sound, the Return meter and Return level; Guide reworded | 1s |
| i5.input_controls_work_from_the_bar | PASS | Enable input, device (3 fake inputs), channel, Monitor, trim, Refresh inputs and disconnect all work from the open bar; settings saved in the project file: {'monitor': True, 'inputTrimDb': -6, 'inputDeviceId': 'd81c2112929153c6e205589cf5a8d5a434e01dccdc4b7eb22c6e9e69ed509888', 'inputChannel': '1'} | 4s |
| i6.input_meter_moves_and_rests_when_hidden | PASS | 1366 px: 10 levels closed, 5 open, still off screen and on another tab, moving again on return; 390 px: 6 levels closed, 6 open, still off screen and on another tab, moving again on return; scaleX, no CSS animation | 26s |
| i7.input_bar_keyboard_and_screen_reader | PASS | real button named 'Input' with aria-controls; Tab reaches it; Enter opens, Space closes (aria-expanded follows); Tab then goes daybreakMicBtn -> daybreakMonitor -> daybreakInputDevice | 2s |
| i8.input_refused_opens_the_bar_and_says_why | PASS | refused: bar opened, says 'The microphone was not allowed, or the input could not be opened. Allo…' (role=alert); retry allowed: reason cleared; later successes leave the bar closed | 4s |
| i9.show_all_controls_opens_the_input_bar | PASS | 1366 px Full Machine, 1366 px Focus, 390 px Full Machine: Show all controls opens both folds and the Input bar, all 7 input fields visible; Show essentials only leaves the bar open; a hand-opened fold does not open it; closed on a fresh load | 13s |
| i10.echo_status_line_no_input_setup_refusal_in_bar_only | PASS | idle line: 'Start the delay when you want echoes. Input set-up is in the Input bar above.'; refused: reason in the bar only (once), Echo back to its idle line; 'Input active: …' and 'Input disconnected…' still reach Echo; a second kind of refusal also bar only | 2s |
| i10b.echo_line_not_left_stale_when_refused_after_starting_the_delay | PASS | refused while connecting, after DelayBtn: 'Delay running. Time sets how far apart t…'; after TestBtn: 'Test sound sent through the delay. You s…' kept (delay running); plain refusal restores 'Delay stopped. Live monitoring…'; reason once, in the bar | 4s |
| i11.guide_says_input_controls_are_in_the_input_bar | PASS | 6 Guide lines name an input control, all say 'Input bar' (Monitor, quick start, feedback fix and 'Input won't connect' included); none send students to Echo's More for input | 1s |
| i14.refusal_wording_and_screen_reader_markup | PASS | refusal: 'The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry.'; drop-down is a group named 'Input set-up'; 'Input level' is on a role=meter (0-100, values seen ['0', '60', '80']); status pill role=status, polite, not rewritten without a change | 6s |
| i12.trim_label_aligned_and_monitor_matches_fields_all_looks | PASS | 1366 px, 10 Looks (garden, studio, sky, neon, dark, storm, reggae, primary, swiss, regal): the three labels start within 0.0 px of each other; trim readout and knob level with the fields; Monitor's box has the fields' surface, edge and corner off, on and disabled (by style and by pixel); on differs from off; Monitor's words at least 9.6:1 | 13s |
| i13.resting_meter_track_reads_as_a_meter_all_looks | PASS | resting track against the bar, lowest of ten Looks closed and open plus the phone: 3.40:1 (regal), all 3:1 or better; Echo's Return meter untouched; level moves and shows in the track in all ten Looks (scaleX, no CSS animation, 4 px tall as before); 1366 px: 116 level readings and 34 screen updates in a second on screen; 0 updates scrolled off screen; 0 readings and 0 updates on another tab; working again on return; 390 px (Garden): track 3.68:1, level moves, 0 updates off screen, 0 readings on another tab | 51s |
| i15.echo_return_meter_screen_reader_markup | PASS | 'Echo return level' is on a role=meter (0-100; values seen as echoes returned ['0', '10', '20', '30']); Input meter markup unchanged, its value stayed 0 while only the Return moved (Test sound); in 1.5 s on screen: Return 56 screen / 18 value updates, Input 29 / 17; 0 updates scrolled off screen; 0 readings on another tab; working again on return | 17s |
| i16.top_bar_height_and_title_position_match_main | PASS | 238 top bars measured (Full Machine and Focus, ten Looks, 20 widths 320 to 1920 px): height within 0.00 px of main's; STILL OPEN (C15b): one label line taller than main at 2 of them, Full Machine 761 to 965 px (garden full 800, garden full 911); phone Focus title centre within 0.00 px of main's (-3.0 px), label whole, one line, centred | 77s |
| r1.returns_untouched_sound_like_main | PASS | export of a 295470-sample project (wet signal -3.3 dB of the whole, all seven effects fed) against origin/main b678bf7: largest sample difference 2.53e-07 (allowed 2e-06, about -114 dB; two exports on one page differ by about 2.5e-7) | 21s |
| r2.each_return_changes_only_its_effect | PASS | all seven returns: Mute, fader -12 dB and balance hard left each change only that effect's wet signal (largest residual 6e-07, allowed 2e-06); wet levels Filter -44 dBFS, Auto Filter -49 dBFS, Distortion -39 dBFS, Chorus -50 dBFS, Delay -50 dBFS, Reverb -59 dBFS, Compression -42 dBFS; live meters: Reverb 2%, Delay 11%, the five unfed returns at rest | 48s |
| r3.solo_rules | FAIL | live Reverb Return solo differs from its export: residual 0.271 of the signal, level +0.06 dB | 29s |
| r4.export_matches_live_with_returns_moved | PASS | Reverb -9 dB L40, Delay muted: residual 0.064, level +0.06 dB; Delay -6 dB, Reverb muted: residual 0.023, level -0.00 dB; both at rest: residual 0.029, level +0.00 dB (allowed 0.2 and 0.5 dB: live hits start between samples, the export's on them) | 26s |
| r5.returns_saved_reloaded_undone | PASS | named save, project file, older project (defaults), undo/redo of a return mute and Reset mixer all behave | 12s |
| r6.mixer_groups_laptop_and_phone | PASS | Main (5) / Returns (Daybreak + 7) / Drums (16), titles, subtitles, send colours, 'after the Mix' line, Returns jump, no sideways spill: 1400 px, 390 px | 5s |
| r7.effects_off_silences_returns | PASS | effects on: returns add -29 dBFS of wet signal; effects off: exactly the dry mix (peak residual 2.4e-07), solo included | 12s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks caused by a save | save steps while playing | longest save step | last change saved after Stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 177.43 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms | n/a |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 180.14 ms | 19 | 0 | 52986 | none | 0 | 40 | 3.8 ms | yes, within 1643 ms |
| control | x4 | 326 / 326 | 0 | 0 | 0 | 25.7 ms | 296.32 ms | 0 | 0 | 0 | 61, 56, 56, 51, 77, 70, 146, 50, 57, 58, 59, 63, 87, 63, 51, 68, 54, 51, 63, 74, 63, 126, 113, 74, 74, 185, 83, 52, 87, 62, 97, 73, 56, 53, 52, 53, 55, 63, 50, 70, 55, 65, 80, 56, 85, 88, 82, 56, 63, 56, 64, 116, 78, 99, 52, 90, 59, 53, 65, 82, 73, 67, 56, 53, 56, 76, 73, 53, 52, 73, 71, 50, 96, 52, 52, 59, 156, 113, 57, 88, 65, 53, 51, 102, 80, 52, 52, 119, 54, 50, 97, 54, 52, 64, 59, 95, 53, 83, 54, 60, 60, 57, 57, 112, 51, 78, 73, 67, 102, 50, 60, 69, 65, 65, 73, 125, 52, 64 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 247.8 ms | 9 | 0 | 52987 | 81, 67, 53, 56, 70, 89, 67, 79, 57, 50, 91, 50, 62, 58, 55, 142, 52, 60, 56, 99, 75, 50, 98, 55, 71, 56, 56, 80, 51, 147, 78, 63, 57, 53, 63, 60, 62, 72, 54, 52, 50, 121, 58, 74, 80, 53, 80, 165, 125, 50, 73, 51, 81, 53, 81, 94, 65, 53, 96, 51, 57, 51, 69, 53, 68, 58, 69, 51, 63, 81, 68, 55, 51, 66, 60, 64, 51 | 0 | 18 | 10.2 ms | yes, within 1709 ms |
| control | x4 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 230.16 ms | 0 | 0 | 0 | 59, 89, 56, 50, 58, 53, 100, 73, 50, 87, 90, 97, 51, 60, 57, 80, 78, 52, 62, 56, 51, 57, 58, 114, 64, 57, 55, 53, 134, 70, 67, 59, 62, 126, 84, 53, 67, 53, 142, 53, 52, 68, 106, 79, 66, 95, 80, 67, 64, 56, 57, 55, 66, 52, 72, 53, 111, 54, 50, 77, 55, 102, 51, 74, 75, 66, 58, 78, 67, 52, 54, 81, 84, 53, 83, 64, 61, 95, 67, 56, 52, 66 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 327 / 327 | 0 | 0 | 0 | 55.0 ms | 255.16 ms | 10 | 0 | 52986 | 62, 70, 57, 83, 58, 65, 51, 51, 80, 85, 52, 71, 59, 52, 73, 76, 70, 52, 67, 54, 71, 56, 76, 56, 92, 62, 56, 75, 87, 51, 106, 54, 52, 80, 56, 95, 87, 125, 98, 58, 62, 70, 69, 82, 53, 56, 133, 72, 50, 54, 57, 58, 74, 53, 56, 106, 53, 50, 117, 51, 60, 99, 51, 53, 60, 107, 52, 55, 51, 57, 68, 58, 55, 71, 52, 79, 62, 51, 52, 74, 64, 52, 62, 70, 122, 56, 119, 50, 59, 74 | 0 | 20 | 4.4 ms | yes, within 1612 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 180.93 ms | 77.9 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 194.37 ms | 85 ms | 0 | 0 | 0 ms |
| 3 | x1 | 323 / 323 | 0 | 0 | 46.29 ms | 180.63 ms | 72.5 ms | 0 | 0 | 0 ms |
| 4 | x4 | 326 / 326 | 0 | 0 | 55.0 ms | 220.82 ms | 220.7 ms | 49 | 60 | 143.7 ms |
| 5 | x4 | 326 / 327 | 1 | 0 | 34.68 ms | 252.91 ms | 213.3 ms | 46 | 50 | 130.9 ms |
| 6 | x4 | 324 / 324 | 0 | 0 | 55.0 ms | 194.75 ms | 232.8 ms | 22 | 33 | 102.4 ms |
