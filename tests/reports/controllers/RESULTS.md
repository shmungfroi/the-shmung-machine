# Regression results (controllers)

- Commit tested: `c30dae7`
- Date: 2026-12-18 01:31 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **82 of 84 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 3s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 5s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 10s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 10s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 8s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 11s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 8s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 11s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 19 saves while playing; control  cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 324/324 steps, 0 late, min slack 43.39 ms, 19 saves while playing; control  cpu x4: 324/324 steps, 0 late, min slack 43.39 ms, 0 saves while playing; autosave cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 10 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 315s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 56.5 ms; x4: 969/969 steps over 3 runs, 0 missed, 0 late, min slack 46.29 ms, worst timer gap 128.8 ms | 322s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 7 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 24s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 14s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 13s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 9s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 10s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 6s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 14s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 13s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 14s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 13s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.43 Controllers | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 19s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 9s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 4s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 3s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 32s |
| a2.inside_the_echoes_shows_the_real_repeats | FAIL | repeats do not fade: heights [43, 29, 29, 17] | 21s |
| a3.essentials_first_two_panels_fold_remembers | PASS | Daybreak Focus: 17 controls showing; Full Machine: 17 controls showing; 110 old ids present; all 59 controls reachable with the folds open; fold state survives reload; phone shows the same essentials with nothing off-screen | 6s |
| a4.auto_filter_is_one_unit_with_its_switch | PASS | 1280 px: switch + 8 controls in one box; 390 px: switch + 8 controls in one box | 4s |
| a7.character_stages_describe_only_the_fragments | PASS | 6 stage names kept; every description is about the fragments; none says darker, saturated or coloured echoes | 4s |
| q4.metronome_not_doubled_on_tempo_change | PASS | 31 clicks heard over 24 tempo changes (4 queued clicks cancelled); none doubled | 16s |
| i1.input_bar_on_top_full_width | PASS | 1366 px Focus: 1120 px wide, Echo starts 14 px below it; 1366 px Full Machine: 1318 px wide, Echo starts 14 px below it; 390 px Full Machine: 372 px wide, Echo starts 12 px below it; 390 px Focus: 370 px wide, Echo starts 12 px below it | 5s |
| i2.input_bar_closed_on_load_and_shows_the_glance | PASS | Focus: closed, shows status, meter, Enable input; Full Machine: closed, shows status, meter, Enable input; stays open across tabs and Focus/Full; nothing stored; closed again after reload | 4s |
| i3.input_bar_opens_down_pushing_the_page | PASS | 1366 px: Echo pushed down 124 px (panel 124 px), back on close; 390 px: Echo pushed down 408 px (panel 408 px), back on close | 4s |
| i4.every_input_control_once_inside_the_bar | PASS | 10 input ids each once, all in the bar, none left in Echo; Echo keeps Start delay, Clear echoes, Test sound, the Return meter and Return level; Guide reworded | 1s |
| i5.input_controls_work_from_the_bar | PASS | Enable input, device (3 fake inputs), channel, Monitor, trim, Refresh inputs and disconnect all work from the open bar; settings saved in the project file: {'monitor': True, 'inputTrimDb': -6, 'inputDeviceId': '10c21043d42c8ed810909df244407862417d3237f5f14073e6cab7e9bd99497e', 'inputChannel': '1'} | 3s |
| i6.input_meter_moves_and_rests_when_hidden | PASS | 1366 px: 8 levels closed, 6 open, still off screen and on another tab, moving again on return; 390 px: 5 levels closed, 4 open, still off screen and on another tab, moving again on return; scaleX, no CSS animation | 25s |
| i7.input_bar_keyboard_and_screen_reader | PASS | real button named 'Input' with aria-controls; Tab reaches it; Enter opens, Space closes (aria-expanded follows); Tab then goes daybreakMicBtn -> daybreakMonitor -> daybreakInputDevice | 2s |
| i8.input_refused_opens_the_bar_and_says_why | PASS | refused: bar opened, says 'The microphone was not allowed, or the input could not be opened. Allo…' (role=alert); retry allowed: reason cleared; later successes leave the bar closed | 4s |
| i9.show_all_controls_opens_the_input_bar | PASS | 1366 px Full Machine, 1366 px Focus, 390 px Full Machine: Show all controls opens both folds and the Input bar, all 7 input fields visible; Show essentials only leaves the bar open; a hand-opened fold does not open it; closed on a fresh load | 13s |
| i10.echo_status_line_no_input_setup_refusal_in_bar_only | PASS | idle line: 'Start the delay when you want echoes. Input set-up is in the Input bar above.'; refused: reason in the bar only (once), Echo back to its idle line; 'Input active: …' and 'Input disconnected…' still reach Echo; a second kind of refusal also bar only | 4s |
| i10b.echo_line_not_left_stale_when_refused_after_starting_the_delay | PASS | refused while connecting, after DelayBtn: 'Delay running. Time sets how far apart t…'; after TestBtn: 'Test sound sent through the delay. You s…' kept (delay running); plain refusal restores 'Delay stopped. Live monitoring…'; reason once, in the bar | 3s |
| i11.guide_says_input_controls_are_in_the_input_bar | PASS | 6 Guide lines name an input control, all say 'Input bar' (Monitor, quick start, feedback fix and 'Input won't connect' included); none send students to Echo's More for input | 1s |
| i14.refusal_wording_and_screen_reader_markup | PASS | refusal: 'The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry.'; drop-down is a group named 'Input set-up'; 'Input level' is on a role=meter (0-100, values seen ['0', '60']); status pill role=status, polite, not rewritten without a change | 7s |
| i12.trim_label_aligned_and_monitor_matches_fields_all_looks | PASS | 1366 px, 10 Looks (garden, studio, sky, neon, dark, storm, reggae, primary, swiss, regal): the three labels start within 0.0 px of each other; trim readout and knob level with the fields; Monitor's box has the fields' surface, edge and corner off, on and disabled (by style and by pixel); on differs from off; Monitor's words at least 9.6:1 | 12s |
| i13.resting_meter_track_reads_as_a_meter_all_looks | PASS | resting track against the bar, lowest of ten Looks closed and open plus the phone: 3.40:1 (regal), all 3:1 or better; Echo's Return meter untouched; level moves and shows in the track in all ten Looks (scaleX, no CSS animation, 4 px tall as before); 1366 px: 110 level readings and 31 screen updates in a second on screen; 0 updates scrolled off screen; 0 readings and 0 updates on another tab; working again on return; 390 px (Garden): track 3.68:1, level moves, 0 updates off screen, 0 readings on another tab | 50s |
| i15.echo_return_meter_screen_reader_markup | PASS | 'Echo return level' is on a role=meter (0-100; values seen as echoes returned ['0', '10', '20', '30']); Input meter markup unchanged, its value stayed 0 while only the Return moved (Test sound); in 1.5 s on screen: Return 59 screen / 26 value updates, Input 30 / 18; 0 updates scrolled off screen; 0 readings on another tab; working again on return | 17s |
| i16.top_bar_height_and_title_position_match_main | FAIL | studio focus, 761 px: top bar is 58.55 px tall, on main it is 47 | 17s |
| r1.returns_untouched_sound_like_main | PASS | export of a 295470-sample project (wet signal -3.3 dB of the whole, all seven effects fed) against baseline b678bf7: largest sample difference 2.46e-07 (allowed 2e-06, about -114 dB; two exports on one page differ by about 2.5e-7) | 18s |
| r2.each_return_changes_only_its_effect | PASS | all seven returns: Mute, fader -12 dB and balance hard left each change only that effect's wet signal (largest residual 7.2e-07, allowed 2e-06); wet levels Filter -44 dBFS, Auto Filter -49 dBFS, Distortion -39 dBFS, Chorus -50 dBFS, Delay -50 dBFS, Reverb -59 dBFS, Compression -42 dBFS; live meters: Reverb 3%, Delay 13%, the five unfed returns at rest | 46s |
| r3.solo_rules | PASS | pad 1 solo keeps its reverb return; a muted return stays silent under a pad solo; Reverb Return solo plays only the reverb; two return solos play both effects; pad solo + Reverb Return solo; Drum Bus solo keeps both returns (solo-safe); Daybreak Return solo no longer shuts the effect returns (sound checked against main by tests/reports/mixer-returns/check/probe_same_sound.py) (each within 8e-06); live Reverb Return solo matches its export (residual 0.060, level +0.06 dB) | 29s |
| r4.export_matches_live_with_returns_moved | PASS | Reverb -9 dB L40, Delay muted: residual 0.064, level +0.06 dB; Delay -6 dB, Reverb muted: residual 0.023, level -0.00 dB; both at rest: residual 0.029, level +0.00 dB (allowed 0.2 and 0.5 dB: live hits start between samples, the export's on them) | 25s |
| r5.returns_saved_reloaded_undone | PASS | named save, project file, older project (defaults), undo/redo of a return mute and Reset mixer all behave | 12s |
| r6.mixer_groups_laptop_and_phone | PASS | Main (5) / Returns (Daybreak + 7) / Drums (16), names, send colours, the line about the Mix (and that it matches the Effects page), Returns jump, fold from the marker (remembered on this device; Enter and Space fold without starting playback; reopened by the Returns button), no sideways spill: 1400 px, 390 px | 12s |
| r7.effects_off_silences_returns | PASS | effects on: returns add -29 dBFS of wet signal; effects off: exactly the dry mix (peak residual 0), solo included | 14s |
| r8.solo_notice | PASS | notice absent with no solo; 'Solo: Reverb Return', 'Solo: 2 returns', 'Solo: 3 channels', one pad by name; on screen at the top and foot of the page, folded too; folded marker says Solo; name opens the group and shows the strip; Clear is one undo step (undo, redo); 1.4 s pulse, off with reduced motion: 1400 px, 390 px | 14s |
| r9.guide_returns_wording | PASS | Mixer entry names the four effects with a Mix and Auto Filter's Return (checked against the words on the Effects page), says Filter and Compression have none, and covers the solo notice and the fold | 2s |
| r10.same_sound_twelve_variants | PASS | against baseline b678bf7 (its project file has mixer keys daybreakReturn, drumBus, live, master, sampler, synth): largest sample difference per variant: 1 as saved 2.7e-07 (main twice 2.5e-07); 2 pre-fader sends, sources pulled down 2.4e-07 (main twice 2.4e-07); 3 Effects switched off 2.4e-07 (main twice 2.4e-07); 4 pad 1 soloed 2.5e-07 (main twice 2.5e-07); 5 Drum Bus soloed 2.5e-07 (main twice 2.5e-07); 6 Synth soloed 2.4e-07 (main twice 2.5e-07); 7 Drum Bus muted 2.5e-07 (main twice 2.5e-07); 8 Daybreak delay running 2.5e-07 (main twice 2.5e-07); 9 Daybreak running, Daybreak Return soloed 0 (main twice 0); 10 Daybreak running, Daybreak Return muted 2.7e-07 (main twice 2.5e-07); 11 Daybreak running, empty Sampler soloed 0 (main twice 0); 12 Mix values at 0 and 100% 2.5e-07 (main twice 2.5e-07) | 117s |
| c1.first_device_bug_gone | PASS | MPK49 listed first (['Akai MPK49', 'Ableton Push 2']); Push bottom-left pad (note 36) still plays on-screen pad 13; listening to MPK49 Port 1 and Push Live Port only | 5s |
| c2.two_controllers_at_once | PASS | MPK49 key and Push pad at the same moment played pads [3, 8]; Push encoder 2 moved Feedback 38->42 while MPK49 knob 3 set Echo level to 0 | 7s |
| c3.unplug_replug_keeps_settings_never_swaps | PASS | Push unplugged: list and button show only the MPK49, which keeps playing; replugged: both back in the same order with Full level and channel 2 kept; settings survive a reload | 7s |
| c4.channel_choice_filters | PASS | MPK49 on channel 1: a channel-2 pad note is ignored and a channel-1 key plays; on All the channel-2 note plays again | 5s |
| c5.push_touch_notes_silent_no_activity | PASS | notes 0-12 from the Push: no sound, no pad, no activity light; 0.9 s of active sensing and MPK49 clock lit nothing; a real pad press does | 6s |
| c6.push_grid_matches_screen_rest_silent_dark | PASS | Push 4x4 matches the screen (Push bottom row plays [13, 14, 15, 16], top row [1, 2, 3, 4]); the other 48 grid notes are silent and were only ever sent 'off' | 7s |
| c7.lights_only_push_live_port | PASS | only the Push Live Port ever received anything (never MPK49 Port 1/2, Push User Port or Other Synth); load colours match the screen; white flash from screen and sequencer; Play light; 5 messages in 1.5 s of a dense 220 BPM pattern; empty pads dark grey; all 64 off on MIDI off, pagehide and switching the Push off; redrawn on enable | 19s |
| c8.push_buttons_and_encoders | PASS | Play toggles start/stop, Metronome and Record toggle with lights following; tempo 100->103->98 (+3, -5 clicks); master -3->0->-5 dB; Feedback 38->40->38; swing 0->11; Tap Tempo (no tap tempo in the app) and User do nothing | 7s |
| c9.deliberate_move_and_pick_up | PASS | 3 s of controller 25 wandering 76-83 left Character at 63 and could not be learned; Feedback 38: no jump on wake (38), followed after crossing (16), held at 80 after an on-screen change until crossed (80 -> 91), asleep after 1.2 s | 14s |
| c10.mpk_knobs_follow_the_page | PASS | synth: knob 5 -> synthCutoff; daybreak: knob 5 -> daybreakHPF; pads: knob 5 -> daybreakHPF; mixer: knob 7 -> Auto Filter Return level (no jump before crossing); markers 1-8 on the eight controls of each page | 19s |
| c11.mpk_faders_and_mute_buttons | PASS | faders 2-8 (controllers 13-19) -> Drum Bus, Sampler, Synth, Live Input, Daybreak Return, Filter Return, Master with pick-up (no jump on wake); controller 12 and button 1 (32) do nothing; buttons 2-8 (33-39) toggle those seven mutes once per 127 | 13s |
| c12.mpk_transport | PASS | 118 plays, 115 goes back to the start while playing (001 · 3 · 02 -> 001 · 1 · 01), 116 does nothing, 117 stops, 119 arms Live record | 7s |
| c13.mpk_fixed_pad_table | PASS | filled with made-up numbers: ch2/71 -> pad 5, ch3/60 -> pad 16, others fall back; shipped table is empty and ch2/71 plays pad 4 as today | 11s |
| c14.learn_map_override_saved_forget | PASS | Learn mapped an unassigned knob to Echo level, overrode knob 1 (Time) with LPF, put an empty Push pad on pad 6 and an MPK button on the Drum Bus mute; touching the pad in Learn played nothing; all saved on the device and working after a reload; Forget cleared them and the profile came back | 27s |
| c15.full_level | PASS | Push hit at 20 plays at 0.157; with Full level on, at 1.0; the MPK49 (switch off) still at 0.157 | 5s |
| c16.panic | PASS | three held Synth notes (9 oscillators) all released by Panic; it sent only light redraws to the Push and nothing to the MPK49 | 5s |
| c17.nothing_in_project_file | PASS | project file made with two controllers, a learned knob and Full level carries none of it; opened and saved again with no controller and with both controllers on, the two files are identical (and match the original apart from the save time and re-encoded sounds) | 13s |
| c18.no_controller_or_midi_off_as_before | PASS | before Enable MIDI: no markers on any page, nothing new visible even in the open MIDI menu, nothing listened to or sent; an unprofiled controller plays as before with no markers | 12s |
| c19.guide_entry | PASS | Keys & MIDI covers Enable MIDI, the list, Push 2 and MPK49, Learn, Forget, Full level, Panic, the MIDI target and Safari | 1s |
| c20.no_midi_browser | PASS | said plainly: 'This browser has no MIDI for web pages (Safari has none). Use Chrome or Edge on a computer.'; pads still play; no errors, no pop-ups | 5s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks caused by a save | save steps while playing | longest save step | last change saved after Stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 179.18 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms | n/a |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 187.35 ms | 19 | 0 | 52990 | none | 0 | 38 | 0.9 ms | yes, within 1601 ms |
| control | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 252.02 ms | 0 | 0 | 0 | 54, 91, 81, 62, 55, 92, 53, 56, 95, 50, 75, 59, 50, 54, 74, 62, 84, 56, 53, 61, 58, 62, 98, 68, 55, 102, 69, 55, 93, 97, 74, 55, 78, 85, 65, 59, 54, 50, 90, 51, 124, 92, 79, 61, 54, 54, 92, 64, 76, 63, 64, 50, 66, 51, 60, 82, 55, 69, 51, 58, 92, 55, 72, 53, 117, 78, 52, 55, 82, 50, 76, 51, 68 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 324 / 324 | 0 | 0 | 0 | 43.39 ms | 207.71 ms | 19 | 0 | 52990 | 70, 52, 57, 72, 62, 85, 50, 107, 50, 94, 71, 61, 51, 72, 69, 53, 73, 66, 52, 63, 56, 56, 55, 50, 50, 66, 56, 51, 81, 94, 50, 69, 53, 73, 60, 72, 59, 52, 56 | 0 | 38 | 5.5 ms | yes, within 1632 ms |
| control | x4 | 324 / 324 | 0 | 0 | 0 | 43.39 ms | 225.07 ms | 0 | 0 | 0 | 53, 56, 93, 77, 51, 50, 62, 50, 56, 95, 50, 92, 81, 51, 60, 68, 58, 79, 56, 62, 53, 51, 59, 53, 67, 71, 59, 54, 99, 55, 98, 66, 92, 51, 85, 82, 58, 55, 72, 60, 63, 61, 60, 69, 57, 64, 66, 60, 65, 76, 55, 71, 58, 65 | 0 | 0 | 0 ms | n/a |
| autosave | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 227.96 ms | 10 | 0 | 52990 | 62, 79, 59, 53, 56, 63, 78, 82, 68, 60, 59, 69, 59, 58, 63, 53, 73, 99, 66, 100, 53, 80, 97, 66, 56, 72, 58, 97, 77, 55, 54, 50, 50, 61, 76, 90, 50, 54, 53, 103, 60, 69 | 0 | 20 | 4.4 ms | yes, within 1631 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 182.29 ms | 46.5 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 181.9 ms | 56.5 ms | 0 | 0 | 0 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 182.55 ms | 0 ms | 0 | 0 | 0 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 46.29 ms | 181.18 ms | 98.9 ms | 0 | 4 | 59.7 ms |
| 5 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 189.32 ms | 128.8 ms | 5 | 5 | 75.6 ms |
| 6 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 183.96 ms | 100.3 ms | 1 | 1 | 58.3 ms |
