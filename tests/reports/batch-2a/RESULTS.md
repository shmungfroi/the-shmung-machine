# Regression results (batch-2a)

- Commit tested: `d68c2da`
- Date: 2026-12-06 09:56 AEDT
- Browser: Google Chrome for Testing 158.0.8127.88, headless, driven by Playwright (`python3 tests/run.py`)
- Result: **32 of 32 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| smoke.load_no_console_errors | PASS | page loaded with no console errors | 2s |
| smoke.every_tab_opens | PASS | opened daybreak, pads, keyboard, synth, sequencer, mixer, effects, guide | 3s |
| smoke.pads_trigger | PASS | 4 pad sounds started | 4s |
| smoke.sequencer_plays_and_stops | PASS | 3 scheduled hits while playing; silent after stop | 9s |
| smoke.save_reload_restore | PASS | named save reopened after reload; pattern and 16 pad sounds back | 9s |
| smoke.project_file_round_trip | PASS | downloaded project file loads back with the same pattern and sounds | 9s |
| b1.live_hits_mark_changed_and_space_stop_saves | PASS | 1 autosave(s) after space-bar stop, holding 4 live hits; restore offered after reload | 10s |
| b1.audio_capture_marks_changed | PASS | captured sample marks the project changed (unsaved-work warning armed) | 7s |
| b2.open_paths_ask_in_page | PASS | in-page box on open save ('Your current work has unsaved changes. Open “AB · first” and…') and project file; Cancel keeps work; no browser pop-ups | 10s |
| b3.timing_autosave_never_late_or_dropped | PASS | control  cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x1: 322/322 steps, 0 late, min slack 55.0 ms, 16 saves while playing; control  cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 324/324 steps, 0 late, min slack 55.0 ms, 12 saves while playing; control  cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 0 saves while playing; autosave cpu x4: 323/323 steps, 0 late, min slack 55.0 ms, 19 saves while playing; x4 totals: control 0 missed/late, autosave 0 missed/late, none near a save | 312s |
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 46.6 ms; x4: 969/969 steps over 3 runs, 0 missed, 0 late, min slack 49.2 ms, worst timer gap 110.6 ms | 320s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 7 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 23s |
| b3.light_save_restores_with_sounds | PASS | light save made while playing restores notes and 16 pad sounds | 12s |
| b3.cold_start_light_save_keeps_kit | PASS | notes restored; 16 pads keep their sounds | 12s |
| b4.failed_save_shown_in_page | PASS | message shown: 'Your work couldn’t be saved in this browser (it may be full or blocked…'; status: 'Autosave failed: save your project file'; download works | 8s |
| b5.code_prefix_and_replace_confirm | PASS | code box shown, bad code refused, name = 'XY · beat', code remembered, same name asks, Cancel keeps, Replace replaces, single slot gone | 8s |
| b5.old_quick_save_joins_list | PASS | the old single-slot save appears as '★ Earlier quick save' | 5s |
| b6.persistent_storage_and_download_reminder | PASS | persist() requested 1x; reminder on stop after 10 min, not while playing, 'Not now' snoozes 15 min, gone after download | 13s |
| b7.live_hit_goes_to_nearest_step | PASS | hit 60 ms early -> step 6 (not 5); hit 60 ms late -> step 10 | 12s |
| b7.early_hit_not_doubled | PASS | recorded on the nearest step, heard once on this pass | 14s |
| b8.live_velocity_kept | PASS | MIDI velocity 30 -> Soft (.65), 80 -> Medium (1), 127 -> Hard (1.25) | 13s |
| b8.onscreen_pad_records_medium | PASS | on-screen pad hit recorded as Medium, as before | 6s |
| b9.one_version_label | PASS | title, header, footer, description, project file and offline cache all say EXP 0.3.34 Corrections | 5s |
| b10.newest_when_online_last_copy_offline | PASS | online: new deploy on next load; offline: app opens (fonts ok: True); old app cache cleared, other app's cache kept | 4s |
| fix.two_tabs_keep_sounds | PASS | AA · tab one: 16/16; AA · tab one again: 16/16; BB · tab two: not listed in this tab; all sounds referenced by 5 saves still stored | 19s |
| fix.save_as_while_playing_not_a_failure | PASS | toast while playing: 'Saved “XY · live”. Its new sounds are stored when you stop.'; after stop the save opens with 16/16 sounds | 9s |
| fix.phone_save_box | PASS | fields [16, 16] px, Save and Cancel on one line, box fits the screen | 1s |
| fix.one_wording_for_project_file | PASS | messages, reminder, status line and Guide all say 'Save project file', like the button | 0s |
| fix.host_redirecting_index_html | PASS | with the worker in charge, /index.html redirected by the host opens (ended at /); offline both addresses open | 4s |
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
| a5.offsets_saved_and_old_locked_project_migrates | PASS | nudges saved in the project file and reloaded; an old project's 4 locks load with the same values and then move with Character as nudges | 3s |
| a6.repeatable_fragments_identical_and_saved | PASS | Repeatable on: 18 fragment events identical across two starts (and again after a save/load); off: runs differ | 32s |

## B3 timing detail

Each run plays a one-bar loop (all 16 steps on pad 1, 120 BPM) while a fake MIDI player hits a pad every 700 ms with Live Record on, so the project changes all the time. "Control" runs have autosave switched off; "autosave" runs save every 2 seconds (15 times more often than the app's real 30 seconds). Slack = how far ahead of the audio clock each hit was handed to the audio engine (negative would mean late).

| run | CPU | steps played / expected | dropped | late | missed/late near a save | min slack | median slack | saves while playing | sound written while playing | biggest save while playing (chars) | long tasks (ms) | long tasks containing a save | save steps while playing | longest save step |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| control | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 179.84 ms | 0 | 0 | 0 | none | 0 | 0 | 0 ms |
| autosave | x1 | 322 / 322 | 0 | 0 | 0 | 55.0 ms | 187.02 ms | 16 | 0 | 52502 | none | 0 | 32 | 1.3 ms |
| control | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 184.23 ms | 0 | 0 | 0 | 77, 51, 50, 104, 69, 51, 61, 51, 50, 57, 53 | 0 | 0 | 0 ms |
| autosave | x4 | 324 / 324 | 0 | 0 | 0 | 55.0 ms | 209.64 ms | 12 | 0 | 52502 | 63, 55, 54, 70, 85, 50, 73, 102, 50, 51, 53, 50, 69, 64, 66, 91, 54, 50 | 0 | 24 | 2.1 ms |
| control | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 180.75 ms | 0 | 0 | 0 | 50, 52, 51, 51, 62, 51, 64, 52, 50 | 0 | 0 | 0 ms |
| autosave | x4 | 323 / 323 | 0 | 0 | 0 | 55.0 ms | 180.82 ms | 19 | 0 | 52502 | 58, 55, 81, 51, 61, 51, 59, 57 | 0 | 38 | 6.4 ms |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 194.89 ms | 0 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 180.25 ms | 46.6 ms | 0 | 0 | 0 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 179.75 ms | 0 ms | 0 | 0 | 0 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 179.95 ms | 104.9 ms | 1 | 0 | 0 ms |
| 5 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 183.31 ms | 110.6 ms | 1 | 3 | 53.7 ms |
| 6 | x4 | 323 / 323 | 0 | 0 | 49.2 ms | 183.08 ms | 106.2 ms | 1 | 3 | 66.9 ms |

## Note from the A5 + A6 build (self-check)

An earlier full run on 28b42a6 gave 30/32. Two existing timing tests failed once each: `b3.timing_autosave_never_late_or_dropped` (x4: one long task contained a save) and `a1.queued_hits_stop_choke_and_tempo_change` (one queued hit after Stop). Both passed when run again. The queued-hits test also fails about 1 run in 4 on the commit before A5/A6 (40fe141: 3 PASS, 1 FAIL with the same message), so this flakiness was already there and wasn't caused by A5/A6. Flagged for the independent check.
