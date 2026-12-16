# Regression results (mixer-returns)

- Commit tested: `0ecdf33`
- Date: 2026-12-17 00:06 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **61 of 61 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 4s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 5s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 11s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 18s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 13s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 15s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 9s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 16s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 324/324 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 19 saves while playing; control  cpu x4: 326/326 steps, 0 late, min slack 44.14 ms, 0 saves while playing; autosave cpu x4: 327/327 steps, 0 late, min slack 55.0 ms, 10 saves while playing; control  cpu x4: 325/325 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 10 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 328s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 0 ms; x4: 969/969 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 117 ms | 326s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 7 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 23s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 15s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 13s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 8s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 9s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 7s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 14s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 13s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 14s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 13s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.42 Returns | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 19s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 9s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 4s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 3s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 32s |
| a2.inside_the_echoes_shows_the_real_repeats | PASS | real repeats drawn and moving; Time 300 ms -> [0.305, 0.3, 0.309] s apart, 1200 ms -> [1.202, 1.205, 1.207]; second/first repeat height at Feedback 20% vs 80% = 0.35 vs 0.89; Hold sustained; no fragment lane at Character 0; not squashed; idle while hidden | 38s |
| a3.essentials_first_two_panels_fold_remembers | PASS | Daybreak Focus: 17 controls showing; Full Machine: 17 controls showing; 110 old ids present; all 59 controls reachable with the folds open; fold state survives reload; phone shows the same essentials with nothing off-screen | 6s |
| a4.auto_filter_is_one_unit_with_its_switch | PASS | 1280 px: switch + 8 controls in one box; 390 px: switch + 8 controls in one box | 4s |
| a7.character_stages_describe_only_the_fragments | PASS | 6 stage names kept; every description is about the fragments; none says darker, saturated or coloured echoes | 4s |
| q4.metronome_not_doubled_on_tempo_change | PASS | 31 clicks heard over 24 tempo changes (4 queued clicks cancelled); none doubled | 16s |
| i1.input_bar_on_top_full_width | PASS | 1366 px Focus: 1120 px wide, Echo starts 14 px below it; 1366 px Full Machine: 1318 px wide, Echo starts 14 px below it; 390 px Full Machine: 372 px wide, Echo starts 12 px below it; 390 px Focus: 370 px wide, Echo starts 12 px below it | 5s |
| i2.input_bar_closed_on_load_and_shows_the_glance | PASS | Focus: closed, shows status, meter, Enable input; Full Machine: closed, shows status, meter, Enable input; stays open across tabs and Focus/Full; nothing stored; closed again after reload | 5s |
| i3.input_bar_opens_down_pushing_the_page | PASS | 1366 px: Echo pushed down 124 px (panel 124 px), back on close; 390 px: Echo pushed down 408 px (panel 408 px), back on close | 4s |
| i4.every_input_control_once_inside_the_bar | PASS | 10 input ids each once, all in the bar, none left in Echo; Echo keeps Start delay, Clear echoes, Test sound, the Return meter and Return level; Guide reworded | 1s |
| i5.input_controls_work_from_the_bar | PASS | Enable input, device (3 fake inputs), channel, Monitor, trim, Refresh inputs and disconnect all work from the open bar; settings saved in the project file: {'monitor': True, 'inputTrimDb': -6, 'inputDeviceId': 'c074796252e8a1ad4c3b22e5ef727601251ada547b83c1ecbda091cb11faa60a', 'inputChannel': '1'} | 3s |
| i6.input_meter_moves_and_rests_when_hidden | PASS | 1366 px: 10 levels closed, 5 open, still off screen and on another tab, moving again on return; 390 px: 4 levels closed, 4 open, still off screen and on another tab, moving again on return; scaleX, no CSS animation | 25s |
| i7.input_bar_keyboard_and_screen_reader | PASS | real button named 'Input' with aria-controls; Tab reaches it; Enter opens, Space closes (aria-expanded follows); Tab then goes daybreakMicBtn -> daybreakMonitor -> daybreakInputDevice | 2s |
| i8.input_refused_opens_the_bar_and_says_why | PASS | refused: bar opened, says 'The microphone was not allowed, or the input could not be opened. Allo…' (role=alert); retry allowed: reason cleared; later successes leave the bar closed | 4s |
| i9.show_all_controls_opens_the_input_bar | PASS | 1366 px Full Machine, 1366 px Focus, 390 px Full Machine: Show all controls opens both folds and the Input bar, all 7 input fields visible; Show essentials only leaves the bar open; a hand-opened fold does not open it; closed on a fresh load | 14s |
| i10.echo_status_line_no_input_setup_refusal_in_bar_only | PASS | idle line: 'Start the delay when you want echoes. Input set-up is in the Input bar above.'; refused: reason in the bar only (once), Echo back to its idle line; 'Input active: …' and 'Input disconnected…' still reach Echo; a second kind of refusal also bar only | 4s |
| i10b.echo_line_not_left_stale_when_refused_after_starting_the_delay | PASS | refused while connecting, after DelayBtn: 'Delay running. Time sets how far apart t…'; after TestBtn: 'Test sound sent through the delay. You s…' kept (delay running); plain refusal restores 'Delay stopped. Live monitoring…'; reason once, in the bar | 3s |
| i11.guide_says_input_controls_are_in_the_input_bar | PASS | 6 Guide lines name an input control, all say 'Input bar' (Monitor, quick start, feedback fix and 'Input won't connect' included); none send students to Echo's More for input | 1s |
| i14.refusal_wording_and_screen_reader_markup | PASS | refusal: 'The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry.'; drop-down is a group named 'Input set-up'; 'Input level' is on a role=meter (0-100, values seen ['0', '80', '90']); status pill role=status, polite, not rewritten without a change | 7s |
| i12.trim_label_aligned_and_monitor_matches_fields_all_looks | PASS | 1366 px, 10 Looks (garden, studio, sky, neon, dark, storm, reggae, primary, swiss, regal): the three labels start within 0.0 px of each other; trim readout and knob level with the fields; Monitor's box has the fields' surface, edge and corner off, on and disabled (by style and by pixel); on differs from off; Monitor's words at least 9.6:1 | 12s |
| i13.resting_meter_track_reads_as_a_meter_all_looks | PASS | resting track against the bar, lowest of ten Looks closed and open plus the phone: 3.40:1 (regal), all 3:1 or better; Echo's Return meter untouched; level moves and shows in the track in all ten Looks (scaleX, no CSS animation, 4 px tall as before); 1366 px: 112 level readings and 30 screen updates in a second on screen; 0 updates scrolled off screen; 0 readings and 0 updates on another tab; working again on return; 390 px (Garden): track 3.68:1, level moves, 0 updates off screen, 0 readings on another tab | 51s |
| i15.echo_return_meter_screen_reader_markup | PASS | 'Echo return level' is on a role=meter (0-100; values seen as echoes returned ['0', '10', '20', '30']); Input meter markup unchanged, its value stayed 0 while only the Return moved (Test sound); in 1.5 s on screen: Return 58 screen / 26 value updates, Input 30 / 18; 0 updates scrolled off screen; 0 readings on another tab; working again on return | 17s |
| i16.top_bar_height_and_title_position_match_main | PASS | 238 top bars measured (Full Machine and Focus, ten Looks, 20 widths 320 to 1920 px): height within 0.00 px of main's; STILL OPEN (C15b): one label line taller than main at 2 of them, Full Machine 761 to 965 px (garden full 800, garden full 911); phone Focus title centre within 0.00 px of main's (-3.0 px), label whole, one line, centred | 77s |
| r1.returns_untouched_sound_like_main | PASS | export of a 295470-sample project (wet signal -3.3 dB of the whole, all seven effects fed) against origin/main b678bf7: largest sample difference 2.53e-07 (allowed 2e-06, about -114 dB; two exports on one page differ by about 2.5e-7) | 21s |
| r2.each_return_changes_only_its_effect | PASS | all seven returns: Mute, fader -12 dB and balance hard left each change only that effect's wet signal (largest residual 7.2e-07, allowed 2e-06); wet levels Filter -44 dBFS, Auto Filter -49 dBFS, Distortion -39 dBFS, Chorus -50 dBFS, Delay -50 dBFS, Reverb -59 dBFS, Compression -42 dBFS; live meters: Reverb 3%, Delay 13%, the five unfed returns at rest | 49s |
| r3.solo_rules | PASS | pad 1 solo keeps its reverb return; a muted return stays silent under a pad solo; Reverb Return solo plays only the reverb; two return solos play both effects; pad solo + Reverb Return solo; Drum Bus solo keeps both returns (solo-safe); Daybreak Return solo silences the effect returns (each within 8e-06); live Reverb Return solo matches its export (residual 0.060, level +0.06 dB) | 29s |
| r4.export_matches_live_with_returns_moved | PASS | Reverb -9 dB L40, Delay muted: residual 0.064, level +0.06 dB; Delay -6 dB, Reverb muted: residual 0.023, level -0.00 dB; both at rest: residual 0.029, level +0.00 dB (allowed 0.2 and 0.5 dB: live hits start between samples, the export's on them) | 27s |
| r5.returns_saved_reloaded_undone | PASS | named save, project file, older project (defaults), undo/redo of a return mute and Reset mixer all behave | 12s |
| r6.mixer_groups_laptop_and_phone | PASS | Main (5) / Returns (Daybreak + 7) / Drums (16), names, send colours, the line about the Mix (and that it matches the Effects page), Returns jump, fold from the marker (remembered on this device, keyboard, reopened by the Returns button), no sideways spill: 1400 px, 390 px | 11s |
| r7.effects_off_silences_returns | PASS | effects on: returns add -29 dBFS of wet signal; effects off: exactly the dry mix (peak residual 2.4e-07), solo included | 15s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks caused by a save | save steps while playing | longest save step | last change saved after Stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 213.71 ms | 0 | 0 | 0 | 58, 75, 61, 64, 50, 72, 87, 51, 57, 53, 56, 80, 84, 58, 54, 63, 53, 60, 56, 51, 50, 59, 69, 62, 57, 74, 56, 62, 62, 64, 60, 77, 65, 53, 57, 57, 57, 60, 56, 52, 59, 58, 51, 50, 50 | 0 | 0 | 0 ms | n/a |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 188.3 ms | 19 | 0 | 52986 | none | 0 | 39 | 2.8 ms | yes, within 1671 ms |
| control | x4 | 326 / 326 | 0 | 0 | 0 | 44.14 ms | 333.53 ms | 0 | 0 | 0 | 57, 75, 66, 58, 100, 75, 58, 54, 53, 53, 51, 74, 60, 74, 107, 50, 86, 95, 84, 55, 68, 65, 56, 52, 50, 50, 55, 110, 52, 65, 76, 141, 66, 100, 69, 59, 62, 65, 113, 80, 56, 104, 69, 50, 54, 85, 73, 102, 85, 52, 54, 76, 64, 74, 62, 54, 92, 80, 65, 95, 81, 57, 56, 114, 143, 134, 85, 84, 146, 93, 69, 55, 137, 106, 64, 52, 55, 57, 114, 67, 55, 60, 68, 60, 115, 73, 51, 152, 122, 74, 91, 74, 64, 86, 64, 63, 60, 58, 69, 84, 75, 50, 63, 63, 65, 54, 64, 52, 52, 53, 55, 57, 68, 61, 98, 86, 52, 66, 56, 50, 85, 54, 60, 81, 54, 84, 65, 119, 76, 62, 55, 54, 110, 62, 71, 66, 51, 68, 60 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 327 / 327 | 0 | 0 | 0 | 55.0 ms | 328.59 ms | 10 | 0 | 52987 | 54, 50, 62, 68, 100, 79, 74, 52, 68, 91, 60, 54, 64, 67, 50, 79, 89, 50, 64, 71, 66, 55, 51, 60, 58, 50, 52, 50, 90, 51, 51, 60, 75, 51, 60, 118, 66, 65, 60, 53, 70, 66, 71, 54, 79, 174, 107, 80, 93, 187, 73, 86, 54, 115, 180, 131, 71, 139, 147, 99, 51, 85, 155, 51, 57, 50, 220, 65, 89, 72, 86, 52, 53, 89, 112, 56, 53, 72, 58, 65, 63, 67, 78, 70, 77, 57, 78, 72, 60, 67, 76, 52, 57, 79, 61, 51, 61, 52, 75, 66, 58, 51, 56, 84, 68, 80, 60, 75, 68, 54, 57, 58, 64, 63, 55, 53, 78, 98, 115, 70, 59, 69, 59, 60, 74, 64, 58, 53, 65, 60, 58, 91, 88, 50, 111, 67, 50, 68, 65, 119, 51, 112, 66, 57, 68, 65, 117, 63, 70, 62, 221, 81, 59, 66, 96, 53, 70, 57, 157, 75, 77, 118, 61, 51, 58, 62, 52, 55, 78, 107, 64, 52, 105, 121, 58, 85, 69, 70, 97, 81, 50, 55, 138, 72, 69 | 0 | 20 | 16.8 ms | yes, within 1756 ms |
| control | x4 | 325 / 325 | 0 | 0 | 0 | 55.0 ms | 267.8 ms | 0 | 0 | 0 | 51, 69, 60, 81, 55, 80, 52, 98, 52, 76, 89, 88, 51, 143, 103, 72, 67, 68, 102, 80, 105, 141, 189, 65, 83, 65, 50, 55, 52, 81, 69, 51, 73, 62, 54, 55, 52, 56, 86, 135, 54, 81, 84, 75, 173, 148, 107, 50, 77, 85, 78, 68, 87, 80, 66, 53, 117, 51, 67, 55, 56, 66, 60, 58, 70, 81, 51, 52, 68, 56, 80, 60, 53, 72, 71, 68, 102, 70, 68, 82, 67, 55, 105, 59, 65, 63, 54, 76, 55, 51, 59, 114, 85, 73, 80, 83, 54, 75, 50, 54, 54, 52, 81, 52, 69, 79, 81, 75, 66, 50, 57, 60, 77, 65, 55 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 306.07 ms | 10 | 0 | 52987 | 82, 64, 62, 52, 60, 50, 80, 73, 52, 50, 53, 84, 53, 59, 55, 53, 81, 52, 73, 50, 52, 69, 59, 89, 91, 54, 65, 77, 70, 54, 51, 55, 108, 90, 85, 51, 92, 95, 53, 60, 58, 60, 129, 50, 67, 66, 52, 191, 59, 89, 65, 121, 66, 71, 79, 58, 63, 50, 66, 121, 52, 58, 51, 52, 155, 54, 54, 112, 70, 62, 72, 53, 58, 100, 53, 59, 77, 70, 55, 70, 76, 51, 51, 78, 71, 58, 57, 55, 102, 115, 68, 79, 58, 100, 82, 78, 53, 63, 57, 69, 54, 78, 68, 50, 69, 65, 71, 78, 82, 92, 54, 52, 85, 68, 91, 50, 80 | 0 | 20 | 4.7 ms | yes, within 1671 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 181.11 ms | 0 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 179.8 ms | 0 ms | 0 | 0 | 0 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 179.86 ms | 0 ms | 0 | 0 | 0 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 179.82 ms | 117 ms | 4 | 4 | 72.2 ms |
| 5 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 180.25 ms | 107.9 ms | 2 | 4 | 54.1 ms |
| 6 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 179.5 ms | 100.5 ms | 1 | 1 | 61.6 ms |
