# EXP 0.3.42 Returns — independent check

17 Dec 2026. Branch `mixer-returns` at `2ef0563`, against `origin/main` `b678bf7` (EXP 0.3.41.1 Bar tidy).
Checked by one Fable agent (claude-fable-5-2) that built none of it. **Independent check.** Report only: no app file, test or
doc was changed, nothing was pushed to `main`. My own view was formed from the code and from running things first; the build and
finish reports were read afterwards and their claims tested.

## Verdict

**NOT READY, by one small Must (M-1). Everything else is READY WITH SHOULDS.**

The headline requirement holds almost everywhere: a project made and saved on `main` exports and plays, sample for sample, the
same on this build (12 project variants exported, 4 live takes, differences no bigger than `main` against itself). The one
exception is a project in which **Daybreak Return is soloed**: this build silences the seven effect returns there, `main` does
not. It is one clause on one line, and the build report says Daybreak Return was "kept as it was", so it reads as an oversight
that a test then locked in.

## Findings

| id | finding and evidence | priority | suggested change |
|---|---|---|---|
| M-1 | **Soloing Daybreak Return now silences all seven effect returns. On `main` they stay open.** So whatever Daybreak Return sends to Reverb, Delay and the rest is heard on `main` and not on this build. A project saved with Daybreak Return soloed sounds different, which breaks the same-sound requirement. Code: `index.html` 9539, `… return !(effectReturnSoloActive() \|\| state.mixer.daybreakReturn.solo) \|\| !!d.solo`. Measured live (project made on `main`, Daybreak Return soloed in the file and sending to Reverb, Delay and Distortion, the same noise burst played into the Daybreak Return strip of each build): after the burst ends `main` has an effect tail of 0.0026 rms, this build has 0.0000; largest sample difference 0.057 against a peak of 0.148. Live gains: `reverbRet`, `delayRet`, `chorusRet` all 0 on this build (truth table, row 7). In the WAV export the only trace is the Distortion offset (1.7e-5), because a soloed Daybreak Return gets nothing fed into it in an export. Test r3 asserts the new behaviour ("Daybreak Return solo should leave the effect returns silent"), so the suite cannot catch it. Not in M4's words, and not what LOG B4 or the build report say was done. | **Must** | Take `\|\| state.mixer.daybreakReturn.solo` out of line 9539, so the seven returns are solo-safe for Daybreak Return as they are for every other source, and change r3's last check to match. If Justin would rather have the new behaviour, that is his call, but it is then a knowing exception to "sounds exactly the same" and belongs in the LOG as a decision. |
| S-1 | **Space on the Returns marker folds the group *and* starts or stops playback.** Measured: marker focused, Space pressed: transport went from Stopped to Running and the group folded; Space again: Stopped and unfolded. Enter only folds. Space on a real button (Mute) does not touch the transport. Cause: the marker is a `div` with `role="button"` (9660), and the app's Space shortcut only stands aside for real `input, select, textarea, button` (10316). A keyboard user folding the group mid-performance stops the music. | Should | Make the marker a real `<button>`, or stop the key event in its handler, or add `[role=button]` to `globalShortcutBlocked`. Add the transport state to r6's keyboard check. |
| S-2 | **A soloed return silences every dry sound, and the reason can be out of sight.** Folded, the only sign is an 8 px yellow dot at the foot of the marker (as in `shots/after-garden-1400-folded.png`; I reproduced it with Reverb Return soloed: Drum Bus, Sampler, Synth and Live all look normal and are silent). Unfolded at 1400 px only Daybreak to Chorus are on screen, so a soloed Delay, Reverb or Compression return is off to the right. Solo is saved in projects, so a student can open a project straight into this. A source solo has always been able to hide like this, but it never silenced the whole dry mix. | Should | One of: open the group whenever a return is soloed (and do not let it fold while one is); or say it in words where the eye already is, for example "Solo: Reverb return" beside the Master strip or in the overview. |
| S-3 | **The Auto Filter line points at a knob that is not called Mix.** The strip says "This fader comes after the Auto Filter Mix on the Effects page." On the Effects page that knob is labelled **Return** (5413: `<span>Return</span>… data-rotary-for="autoFilterMix"`). Test r6 passes because it looks for the control's internal id (`autoFilterMix`), not the word on screen. It also leaves two different things called an Auto Filter return: the knob on the Effects page and the strip in the mixer. Distortion, Chorus, Delay and Reverb do say Mix. | Should | Either rename that knob to Mix (a change to the Effects page, Justin's decision), or make Auto Filter's line "This fader comes after Auto Filter's Return knob on the Effects page." Make r6 read the visible label. |
| S-4 | **The Guide still says every return "comes after the effect's Mix on the Effects page, so both turn it up or down"** (5894). Not true for Filter and Compression (no Mix; confirmed, their strips say so correctly) and misnamed for Auto Filter (S-3). The Guide also does not mention that the group folds. LOG F4. | Should | Suggested: "Most effects also have a Mix on the Effects page (Auto Filter calls it Return). The return fader comes after it, so both turn the effect up or down. Filter and Compression have no Mix: their return fader is the only level." Plus one line on folding. |
| S-5 | **Test r1 is narrower than "same sound" needs, and r3 enshrines M-1.** r1 uses Drum Bus sends only, all post-fader, all at 50, every pad at centre, no solo, mute or bypass, no Daybreak, and compares exports only. It could pass with the stereo image, pre-fader sends, solo states or the live engine wrong. My probes cover those (below) and found M-1, which r1 cannot see. | Should | Fold the probe's variants into the suite (`check/probe_same_sound.py`, `check/probe_live.py`): pans, pre sends, solos and mutes saved in the file, bypass, Daybreak running, and one live sample-exact take. |
| C-1 | **The suite's live recorder loses audio on this machine.** r3 and r4 record with a main-thread recorder; in my first live probe the same recorder showed 21 to 34 irregular block boundaries in 64 and jumps of 0.38 in a steady tone of amplitude 0.23 (no such jump exists: an audio-thread recorder on the same signal shows 0.008, the tone's own slope). That is why r3/r4 need a 0.2 tolerance and a second take. They still pass; they are just loose. | Could | Use the audio-thread recorder from `check/probe_live.py` (every block stamped with its frame number, 0 gaps in all runs). |
| C-2 | **Balance hard left adds the right side into the left** (it does not just turn the right down), so a centred effect gets about 6 dB louder in the left speaker at hard left. Same law as Drum Bus and Daybreak Return today, and r2 tests for exactly this, so it is deliberate and consistent. Worth knowing before answering B1. The knob's screen-reader name says "… Return pan" while the label says Balance. | Could | Leave; or a true balance law for all stereo strips as its own job. Rename the knob's `aria-label` to "balance". |
| C-3 | **Seven near-identical sentences side by side** ("This fader comes after the … Mix on the Effects page.") is the one place the new strips read as generated; on the phone each is six or seven lines under Mute and Solo. Nothing is clipped (measured at 1400, 1000 and 390 px: no name, label or line cut off, no sideways page scroll). | Could | Justin's eye (rule 6). An option: say it once for the group and keep the strip line only for Filter and Compression, where it differs. |
| C-4 | In the dark Looks the short piece of fader slot above the knob is white on Chorus, Delay and Reverb and dark on Filter, Auto Filter and Distortion (visible in `after-sheet-1400-returns.png`: Dark, Storm, Reggae, Regal; the reverse in the light Looks). Looks like the browser choosing a contrasting track colour per fader colour; cause not confirmed. Source strips have it too (Master), but eight returns in a row show it up. | Could | Set the track colour explicitly for mixer faders. |
| C-5 | Pressing Solo from the keyboard drops focus to the page body, because every Solo redraws the whole mixer (measured on a return; the same code serves every strip, on `main` too). | Could | Put focus back on the same button after the redraw. |
| C-6 | Moving a fader with the arrow keys, then Undo, then Redo, brings back only the first step (moved 0 to -3.0 dB in six presses; Undo 0.0; Redo -0.5). The Undo button also just says "Undo change" for a mixer fader. Generic undo code, not changed by this batch; found while testing return undo. A drag on the balance knob, Mute and Solo undo correctly; a mouse drag on a return fader was not tried. | Could | Separate small fix. |
| C-7 | Daybreak's "Test sound" plays its direct blip into the dry sum (9355), so it is silent while a return is soloed. The metronome goes straight to the master (9091) and is not affected. | Could | Leave, or route the test blip to the master. |
| C-8 | Phone tap targets: Returns marker 36 px wide (full height), Mute and Solo 33 x 34 px, balance knob 32 px. Only the marker is new; the others are as on `main`. | Could | 44 px marker on phones if the fold stays. |
| C-9 | A file or save made on this build and opened on `main` loads without error and keeps everything except the return settings, which `main` ignores; saving again from `main` drops them (measured, below). Expected, and harmless while the two sites briefly differ, but a return soloed or muted on the new build will be heard at full on the old one. | Could | None needed. |

## Decisions M1 to M7

| | status | evidence |
|---|---|---|
| M1 all seven, Returns group with Daybreak Return, Main \| Returns \| Drums | met | r6 at 1400 and 390 px; my UI probe at 1400, 1000 and 390 px (8 return strips, order as specified) |
| M2 Mix kept, return fader after it at 0 dB, same sound | met | `updateEffectGraph` untouched in the diff; live gains read back: every return fader 1, balance 0, dry sum 1; export and live same-sound measurements below |
| M3 no sends from the new returns | met | strips have 0 send knobs (r6); descriptor `sendKeys: []` (9463); return channels are built with no send nodes |
| M4 console solo | **met in part** | The three sentences of M4 hold for the seven new returns (truth table rows 2 to 6, 8 to 13). Not covered by M4 and changed without being reported: M-1. Kept from before and reported by the builder: B3 (row 10), B4 (rows 4 to 6: a soloed source's Daybreak echo is silenced) |
| M5 phones: same scrolling mixer, Returns after Main | met | r6 at 390 px; probe at 390 px (phone layout, no sideways page scroll, nothing clipped) |
| M6 EXP 0.3.42 Returns | met | title, description, header, footer, `SHMUNG_VERSION`, `sw.js` comment and cache name, `VERSION` in `tests/run.py` all read "EXP 0.3.42 Returns"; b9 passes; older numbers survive only in dated comments |
| M7 Effects on/off silences all seven | met | r7; export variant 3 (bypass saved in the file) identical to `main`; with Reverb Return soloed and effects off the Mix gain reads 0 (row 14) |

## Test plan (section 5)

| item | status | evidence |
|---|---|---|
| Same sound as `main`, strips untouched | **met, except M-1** | my measurements below; r1 passes (2.5e-7) |
| Each return's fader, pan, mute, solo change only its effect; meter only when fed | met | r2 (largest residual 7.2e-7), not re-measured by me beyond the live gains |
| Solo rules with pads, Sampler, Synth, Live Input, Daybreak | met for the rules as written; see M-1 | truth table: Sampler, Synth and Live Input now checked in the live engine (the builder had not) |
| Export matches what is heard with return faders moved | met | r4 passes (residual 0.02 to 0.06, level within 0.06 dB); the export builds its return strips with the same function as the live engine (8244 to 8250 against 6680) and reads the same audible/level/balance rules. I did not make a second export-against-live recording of my own |
| Save, reload, undo, redo; old project opens at defaults | met | r5; my probe: a real `main` project (no return keys in the file) opens with returns at 0 dB, centre, unmuted, unsoloed and sounds the same; undo/redo of fader, balance, Solo; Reset mixer; fold is not an edit |
| Full suite; power before and after | suite met; power not re-measured | 61 of 61 below. The finish report's power figures were not repeated; I measured leaks instead (none) |
| Screenshots in ten Looks and Garden on a phone, shown to Justin | made; **Justin has not yet looked** (rule 6) | `shots/`: I looked at the five named sheets and drove Garden, Neon and Swiss myself |

## Same-sound measurement

**Does r1 prove it on its own? No.** r1's project sends only the Drum Bus to the effects, post-fader, with everything at centre, and
compares one export. So I made a harder project by driving `main` itself and saving it there (its file has no return keys), then
opened variants of that file in both builds. Project: four pads with a pattern, panned L60, R80, centre and hard left; a synth line
panned R45; sends from pads, Drum Bus and Synth to all seven effects; pads sent to Daybreak and Daybreak Return sent to Reverb, Delay
and Distortion; Mix values off their defaults (Auto Filter 70, Distortion 35 with Drive 55, Chorus 80, Delay 25, Reverb 60); Drum Bus
at -4 dB and balance L30. The exports are truly stereo (left minus right is about 80 % of the signal), so a wrong pan law would show.

**Export, each app's own Export button, `main` against this build** (`check/probe_same_sound.py`; reverb impulse fixed as in r1):

| project variant (all are files `main` could have written) | largest sample difference | `main` against itself |
|---|---|---|
| 1 as saved | 2.7e-7 | 2.7e-7 |
| 2 pre-fader sends on pads, Drum Bus and Synth, sources pulled down | 2.4e-7 | 2.4e-7 |
| 3 Effects switched off in the file | 2.4e-7 | 2.4e-7 |
| 4 pad 1 soloed in the file | 2.5e-7 | 2.5e-7 |
| 5 Drum Bus soloed | 2.5e-7 | 2.5e-7 |
| 6 Synth soloed | 2.4e-7 | 2.4e-7 |
| 7 Drum Bus muted | 0 | 2.5e-7 |
| 8 Daybreak delay running | 2.5e-7 | 2.5e-7 |
| 9 as 8, **Daybreak Return soloed** | **1.7e-5** (both near silent; the Distortion offset is there on `main`, gone here: M-1) | 0 |
| 10 as 8, Daybreak Return muted | 2.5e-7 | 2.5e-7 |
| 11 as 8, Sampler (empty) soloed | 0 | 0 |
| 12 Mix values at 0 and 100 % | 2.5e-7 | 2.5e-7 |

Same length in every case, no console errors. 2.5e-7 is about -132 dB, and is what two exports of one project on one page differ by.

**Live engine, `main` against this build** (`check/probe_live.py`). The same stereo noise bursts are started on an exact processing
block into two pad channels and the Synth channel, and what reaches the speakers is recorded on the audio thread with every block's
frame number, so the two builds are compared on the same sample with no lining-up by ear:

| pair | largest difference, same sample | if one is shifted by a single sample |
|---|---|---|
| `main` against `main` again | 2.4e-7 | 0.42 |
| this build against itself | 2.4e-7 | 0.42 |
| **`main` against this build** | **2.4e-7** | 0.42 |
| second takes, `main` against this build | 2.4e-7 | 0.42 |
| Daybreak Return soloed in the file | **0.057** (peak 0.148); tail 0.0026 on `main`, 0 here | M-1 |

So, live: no added delay (not one sample), the same level, the same stereo image (the take's left and right differ by 0.029 rms
against 0.030 to 0.033 per side). After loading, every return reads fader 1, balance 0, two-channel fixed input; dry sum 1.

**Other points asked about**

- Stereo panner at centre: a two-channel input passes straight through (measured above on true stereo). A one-channel input would
  lose 3 dB, so the return's input is fixed at two channels (6610 to 6618); in practice every send is taken after a channel's panner
  and is already stereo. Correct and, as far as I can find, the only safe way to do it.
- Mute, unmute, solo and unsolo of a return under a steady 200 Hz tone: the largest jump between neighbouring samples over the whole
  take is 0.0080, exactly the tone's own largest step. Level falls to 0 and comes back to 0.2314 (was 0.2314). No click.
- Constant offset: Distortion gives about 1.7e-5 with nothing sent to it, on `main` too (seen in the silence before my burst on both).
  A return fader at +12 dB or balance hard over can lift that to about 7e-5 (-84 dB). Inaudible.
- Export wiring against live wiring: same function for the strip, same audible rule, same level and balance clamp, same dry-sum rule
  (`dryPathOpen`, 9531, used at 8250 and 9597). The Mix and bypass gains are unchanged from `main` in both.

**What this does and does not prove.** It proves the exports and the live signal path are the same for the cases listed, in headless
Chrome at 44.1 kHz. It does not cover: Chorus and Auto Filter in the live comparison (their sweep position depends on when the page
was opened, so two pages never match, `main` against `main` included; they are covered in the export and use the identical return
wiring); real microphone input through Daybreak; Safari, Firefox or a phone; 48 kHz. The live probe ran on copies of both builds with
one line changed so the page's state could be read (`const state = window.__S = {`); the export probe ran on the untouched files.

## Solo and mute truth table

Read from the live engine after each set of presses (`check/probe_live.py`; 1 = open, 0 = shut). Setup: pad 1 sends to Reverb, pad 2
to Delay, Sampler to Reverb and Daybreak, Synth to Delay, Live Input to Reverb, pad 1 to Daybreak, Daybreak Return to Reverb.
"Same as main" compares the gains read on `main` for the same presses.

| # | pressed | what you hear | M4's words | same as `main` |
|---|---|---|---|---|
| 1 | nothing | everything | | yes |
| 2 | Solo pad 1 | pad 1 and its effects; other pads silent and their sends cut. Sampler, Synth, Live Input and Daybreak Return carry on (a pad solo has only ever silenced other pads). All returns open | matches | yes |
| 3 | Solo Drum Bus | all pads and their effects; Sampler, Synth, Live, Daybreak Return silent with their sends cut. All returns open | matches | yes |
| 4 | Solo Sampler | Sampler and its Reverb. Its send still feeds Daybreak, but Daybreak Return is silent (B4) | matches for the seven; Daybreak not | yes |
| 5 | Solo Synth | Synth and its Delay; everything else silent | matches | yes |
| 6 | Solo Live Input | Live Input and its Reverb; everything else silent | matches | yes |
| 7 | Solo Daybreak Return | Daybreak Return only, and only what is already echoing (every source's send to it is cut). **All seven effect returns shut**, so its own sends to Reverb and the rest are not heard | not in M4 | **no: on `main` the effects stay open (M-1)** |
| 8 | Solo Reverb Return | only the reverb. Every dry sound is shut at the sum, after the faders, so pre and post sends still feed; the other six returns shut | matches | new |
| 9 | Solo Reverb and Delay Returns | both effects, nothing dry | matches | new |
| 10 | Solo pad 1 and Reverb Return | pad 1 dry, and also Sampler, Synth, Live Input and Daybreak Return dry (B3); pad 2 silent; of the effects only Reverb, fed by everything still sounding | a musician would expect pad 1 and its reverb only | new |
| 11 | Solo Sampler and Reverb Return | Sampler dry and the Sampler's reverb only | as expected | new |
| 12 | Solo Daybreak Return and Reverb Return | Daybreak Return and its reverb | as expected | new |
| 13 | Solo pad 1, Mute Reverb Return | as row 2 with no reverb anywhere | matches ("mute silences that effect everywhere") | new |
| 14 | Solo and Mute the same return | silence: Mute wins and the dry sum stays shut | reasonable | new |
| 15 | Solo Reverb Return, Mute Sampler (or Drum Bus) | reverb without that source: a muted source's sends are cut, pre-fader ones too | as on `main` for mutes | new |
| 16 | Solo Reverb Return, Effects off | silence (the Reverb Mix gain goes to 0) | M7 | new |
| 17 | Mute Daybreak Return | no Daybreak, and its sends to the effects are cut | | yes |

Rows 2 to 6 answer "Sampler, Synth, Live Input", which the builder had not tested: they behave exactly as the Drum Bus does.

## Saved data

`check/probe_data_ui.py`, with both builds served from one address so they share browser storage, as the live site and an older
cached copy would.

- **Made on `main`, opened here:** returns at 0 dB, centre, unmuted, unsoloed; sound identical (variants 1 to 8, 10 to 12).
- **Made here, opened on `main`** (Reverb Return -6 dB, Chorus balance L50, Delay Return muted, Compression Return soloed): the named
  save and the project file both open with no error and no pop-up; pattern, 16 pad sounds and sends intact; it exports. `main` ignores
  the seven new keys and does not write them back (its re-saved file has only the six old mixer keys).
- **Back on this build:** its own save is untouched by `main` having been there (returns as left); the save `main` wrote opens with
  returns at defaults. No crash, no corruption in either direction.
- **Undo and redo:** fader (keyboard: see C-6), balance knob drag, Solo click all undo; r5 covers Mute, Reset mixer, file and named save.
  Folding the group is not an edit and does not touch the project.
- **Autosave while playing:** the state grows by seven four-value entries. Suite timing tests: b3, 16 autosaves while playing, 0 late,
  0 dropped, at full speed and slowed 4x; a1, 966/966 and 970/970 steps, 0 missed, 0 late. Both first time.

## Meters and leaks

Counted in the page (`check/probe_data_ui.py leaks`): audio nodes created, listeners added to the document and the window, repeating
timers, screen-refresh callbacks per second, page elements.

| | audio nodes made | document listeners | window listeners | timers | refresh callbacks a second | elements |
|---|---|---|---|---|---|---|
| Mixer open | 197 | 45 | 26 | 3 | 305 | 4654 |
| after folding and unfolding 20 times | 197 | 45 | 26 | 3 | 305 | 4654 |
| after 20 Solo clicks (each redraws the mixer) | 197 | 45 | 26 | 3 | 305 | 4654 |
| after leaving and reopening the Mixer 10 times, 5 Returns jumps | 197 | 45 | 26 | 3 | 300 | 4654 |
| after Reset mixer | 197 | 45 | 26 | 3 | 300 | 4654 |

Nothing leaks: no node, analyser, listener or timer is made again by redrawing or folding. The seven new meters are read in the one
existing loop. Power itself was not re-measured (the finish report's 4 to 5 points is the builder's figure).

## The look, keyboard and wording

- Driven at 1400, 1000 and 390 px in Garden (the default, and the only Look on phones), Neon and Swiss: no name, sub-line, note or
  overview label clipped; no sideways page scroll; the eight strips share one height and line up. The builder's ten-Look sheets match
  what I saw. Things for Justin's eye: C-3, C-4, and that Daybreak and Delay are both blue (finish report).
- Fold: `role="button"`, `tabindex="0"`, `aria-expanded` true/false, label "Returns. Hide the return strips" / "Returns, hidden, 1
  muted, 1 on solo. Show the return strips"; a visible focus ring; Enter works; focus stays on the marker. Space: S-1.
- Wording is plain and Australian. Filter and Compression lines are true. Auto Filter's is not quite (S-3). The Guide: S-4.
- No machine-made tells beyond C-3: no accent stripes, no new capitals (the sideways "RETURNS" matches the existing "MAIN" and "DRUMS").

## Housekeeping

- Browser pop-ups: none added (one `confirm(` call on `main`, one here, the same one); the suite and my probes counted 0 dialogs.
- Student names: none in the diff (app, tests, reports, logs).
- `preview/`, `fonts/`, icons, `manifest.webmanifest`, `netlify.toml`, `tools/`, `CLAUDE.md`, `USAGE.md`: unchanged.
- Diff shape: `index.html` 126 lines added, 34 removed, every hunk is this batch (version labels, state, engine, export, solo,
  load, mixer drawing, Guide, styles). Nothing unrelated.

## Full suite

`REPORT_BATCH=mixer-returns-check python3 tests/run.py`, once, with nothing else running: **61 of 61 PASS**, first time, no reruns
(Chrome for Testing 158, headless). a1, a2 and b3 all passed first time. Results are in `tests/reports/mixer-returns-check/`
(left untracked, not committed).

## The builders' open questions: advice

| id | advice |
|---|---|
| B1 Balance, not Pan | Keep "Balance"; it matches Drum Bus and Daybreak Return. Know that hard left adds the right side into the left (C-2). |
| B2 Returns button in the overview | Keep. It also reopens a folded group. |
| B3 pad solo plus return solo lets the other sources through | Keep for this build: it is how a pad solo has always worked (row 10). Making a pad solo silence the other sources is a separate change that would alter existing behaviour. |
| B4 Daybreak Return does not follow M4 | First fix M-1 so this build leaves Daybreak Return exactly as `main` has it. Then yes, worth its own small job with its own decision: a soloed Sampler loses its Daybreak echo (rows 4 to 6), which a student will not expect now that Daybreak sits in Returns. |
| B5 live and export differ for some pads on `main` | Yes, investigate separately. I did not re-measure it; note C-1 first, because the recorder that produced those figures loses audio on this machine. |
| F1 the fold | Keep, with S-1 fixed and S-2 answered. No leak, remembered per device, not an edit. |
| F2 short names with "Return" under | Keep. One correction to the report: the full name is in a tooltip, which screen readers do not reliably read; only the balance knob's label carries "Reverb Return". |
| F3 no colour cap, quieter surface | Keep, subject to Justin's eye. It does separate the three groups. |
| F4 Guide line | Change it (S-4), and settle Auto Filter's "Return" against "Mix" at the same time (S-3). |
| F5 meters read while off screen or folded | Low priority, separate job. No leak; cost is the builder's 4 to 5 points, not re-measured. |

## Not checked, or could not be

- Real hardware: no dual-core laptop, no phone, no real audio output. Headless Chrome only, at 44.1 kHz. No Safari or Firefox.
- Power use was not re-measured.
- Live Chorus and Auto Filter against `main` sample for sample (not possible: free-running sweeps); covered by export only.
- A real microphone through Daybreak; MIDI; an export-against-live recording of my own (r4 relied on, with C-1 in mind).
- Seven of the ten Looks were judged from the builder's screenshots, not driven.
- A real screen reader. Roles, names and states were read from the page.
- The service worker update from 0.3.41.1 to 0.3.42 on a device with the old copy cached (b9/b10 in the suite cover the cache name).
- B5's figures.

## How this was done

One agent (claude-fable-5-2), no other model or agent. Every result above is an **independent check** except where a suite test
written by the builders is named as the evidence (r1 to r7, b3, a1, b9), which is the builders' test run by me. Probe scripts:
`tests/reports/mixer-returns/check/` (`probe_same_sound.py`, `probe_live.py`, `probe_data_ui.py`); they need `main` and this build
unpacked outside the repo.

---

## After the check: M-1 fixed (17 Dec 2026, by the coordinating Claude session, not by the checker)

- **M-1 fixed.** The clause `|| state.mixer.daybreakReturn.solo` is removed from `descriptorAudible`, so a Daybreak Return solo leaves the seven effect returns open, as on `main`. This is a Must regression of something already approved (same sound), fixed at once as the build method allows. Whether Daybreak Return should later follow the new solo rules is still Justin's decision (LOG B4).
- Test r3 no longer asserts the wrong behaviour.
- **Self-check, not an independent re-check:** the checker's own `probe_same_sound.py` re-run against `origin/main`: all 12 variants now match, including variant 9 (Daybreak Return soloed in the file: difference 0). Return tests r1–r7: 7 of 7.
- **Not done since the fix:** a full-suite run (61 passed on the commit before it), and the live-engine probe for the soloed case.
- S-1 to S-5 and the Coulds are not fixed. They wait for Justin's decisions.

---

## Re-check of fixes (2fd49a2)

17 Dec 2026. Same checker (one Fable agent, claude-fable-5-2), **independent check** of the fixes only; I built none of them.
Report only: nothing but this section and one probe script (`check/probe_recheck.py`) was added. Baseline `origin/main` is still `b678bf7`.

### Verdict

**READY WITH SHOULDS.** M-1 is fixed in the live engine as well as the export, S-1 to S-5 are fixed, nothing the fixes touched is
broken, and the full suite is 64 of 64. One Should remains (N-1, a test that goes blind after release) and one decision already
in the LOG (G3). Rule 6 still stands: Justin has not yet looked at the screenshots, and nothing goes to `main` without his "push".

### Per id

| id | result | evidence |
|---|---|---|
| M-1 Daybreak Return solo shut the effect returns | **Fixed, live and export** | Line 9562 no longer has the clause. **Live** (my probe, project made on `main`, Daybreak Return soloed in the file and sending to Reverb, Delay and Distortion, the same burst into the Daybreak Return strip): `main` against this build 2.4e-7 on the same sample (was 0.057); effect tail 0.002629 rms on both (was 0.0026 against 0). Live, project as saved: 2.5e-7, one-sample shift 0.42, so still no added delay. **Export**: r10, all 12 variants within 2.7e-7, variant 9 difference 0 |
| S-1 Space on the marker also played | **Fixed** | The marker is a real `<button>` (no `role`, `aria-expanded` kept). Space folds and focus stays; transport untouched, stopped or playing (while playing, Space on the marker folded and playback carried on). Space with nothing focused still plays and stops; Space on a Mute button still only mutes. Tab order: Live Input's last send, the marker, then Daybreak Return |
| S-2 a solo could silence the mix out of sight | **Fixed on the Mixer page.** Not covered off it (G3, below) | See "The solo notice" |
| S-3 Auto Filter line named a Mix | **Fixed, as LOG D3 reads Justin's "rename to return"** | The strip and its tooltip say "…after the Auto Filter Return on the Effects page"; the Effects page knob is unchanged. r6 now reads the word printed beside each knob. If Justin meant something else by "rename to return", that is the one thing to confirm |
| S-4 Guide | **Fixed** | The Mixer entry names the four effects with a Mix, Auto Filter's Return knob, that Filter and Compression have neither, the solo notice, Clear and the fold (5916 to 5918); r9 checks the sentences and that they agree with the Effects page |
| S-5 r1 too narrow | **Fixed, with N-1** | r10 is my twelve-variant probe; passes at 2.4 to 2.7e-7 |

### The solo notice (S-2), point by point

- **Clear goes the same way as the Solo buttons.** Three solos on (Delay Return, pad 1, Synth), then Clear: every solo flag off, the
  engine fully open, the notice gone, and the end state identical to switching the same three off with their own buttons. One undo
  step ("Undo solo clear"); Undo brings all three back, Redo clears again. A project saved after Clear has no solo in it.
  **Heard, not just read:** two test tones that the solos were silencing came back after Clear (0 to 0.333), went silent after Undo,
  came back after Redo. **No click:** the largest jump between samples across the Clear is 0.011718, the same as the tones on their
  own once settled (0.011718). (A gain read-out on two strips looked stale after Undo in my first run; the audio showed it was the
  read-out, on strips whose test tone had just stopped, not the engine.)
- **On loading a project with a solo saved in it:** 54 cases, all shown and whole on screen once the Mixer is open: nine kinds of
  solo (a pad, Drum Bus, Sampler, Synth, Live Input, Daybreak Return, Reverb Return, two returns, a pad plus a return) at 1400, 1000
  and 390 px, group open and folded. Wording as built ("Solo: 808 Boom Kick", "Solo: Drum Bus", "Solo: 2 returns", "Solo: 2
  channels"). Folded with a return or Daybreak Return on solo the marker says Solo. No console errors.
  **Off the Mixer page there is no sign at all** (after a load you are on Pads: notice not visible, the word Solo nowhere on screen).
  That is the builder's open question G3, and it is the remaining part of my original worry.
- **What the held line covers.** It hides a band 46 px high on a laptop, 50 px on a phone, at the foot of the screen. On a tall
  window that is the last row of send labels (1400 x 900). On a short one it lands on something that matters until you scroll:
  Mute and Solo at 1400 x 700, the first send knobs at 390 x 667. **Everything can be reached:** with the page scrolled to its
  foot the line sits under the console and covers nothing (checked every strip, five window sizes, 0 controls covered).
- **Layout shift when Solo is pressed:** none in the console. Strips and console do not move by a pixel. The line itself grows from
  24 to 46 px on a laptop, so the panel and page get 22 px longer below it; on the phone nothing changes size.
- **Cost of the pulse:** CSS opacity only. With a solo on: no new timer, no timeouts, the same 300 screen-refresh callbacks a second
  as without, **0 layouts**, 60 style updates a second (it is drawn on the main thread on this machine, which has no graphics card).
  Main thread busy, Mixer open and stopped, three rounds of 8 s: 6.5, 6.5, 5.6 % with no solo; 7.4, 7.4, 7.4 % with the notice
  pulsing; 9.1, 7.7, 7.0 % with the folded marker pulsing too. About one point. One animation runs (`mixerSoloPulse`, opacity).
  **Reduced motion:** 0 animations running; the notice stays solid.
- **Screen reader (read from the page, no real screen reader used):** the notice is `role="status"`, holding two real buttons with
  plain names ("Solo: Delay Return", "Clear"). While the same solo stays on, redraws do not change its text (one attribute write,
  the tooltip, across two mutes and leaving and reopening the Mixer), so it should not repeat itself. Two soft spots: the region is
  hidden when idle, and some screen readers do not announce a status region at the moment it first appears; and Clear from the
  keyboard leaves focus on the page body, because the button you pressed has gone.
- **Contrast, all ten Looks:** text on the Solo colour is 7.1:1 (Sky, Neon), 7.3:1 (Primary, Swiss, which use their ink as the
  builder says), 10.2:1 (Garden) and 11.0:1 (the other five) at full strength. At the faintest point of each pulse the whole button
  is 58 % there, and against the page that is about 4.0 to 4.5:1 in the six dark Looks and **2.7 to 2.8:1 in Sky, Neon, Primary and
  Swiss**. Readable in the screenshots, but soft for a moment in every 1.4 s. The folded "Solo" tag uses the same colours.

### Anything broken by the fixes

- The fold is still on this device only: `shmungMixerReturnsFolded` in browser storage, nothing about it in a saved project file, and
  folding is not an undo step.
- Phone layout: no sideways page scroll, notice whole on screen above the tab bar; the three hints give way to it while a solo is on.
- Ten Looks: `solo-sheet-looks.png` and my own captures agree; nothing clipped or misplaced.
- `solo-garden-1400.png`: **a scrolled capture, not an overlap.** The page was scrolled about 140 px, so the strip heads sit under
  the top bar, which is see-through and stays put; the faint "Reset mixer" is the page behind it. With the page at its top
  (my capture at 1400 x 700 and 1400 x 900) "Reset mixer" is in its place and nothing overlaps.
- No leaks were re-counted; the notice's two listeners are bound once (`dataset.bound`) and the marker's is on an element that is
  thrown away with each redraw, as before.

### The new tests

| test | does it test what it says? |
|---|---|
| r8 | Yes for what it lists (words, on screen at top and foot of the page, folded, find, Clear with undo and redo, pulse, reduced motion, 1400 and 390 px). It does not load a project with a solo in it and does not listen after Clear; both are covered above and pass. |
| r9 | Yes: seven sentences, the old sentence gone, and the knob words read off the Effects page. |
| r10 | Yes, and the tolerance rule is sound: allowed = the larger of `main` against itself and 2e-6. M-1 showed as 1.7e-5 in variant 9, eight times over the limit, so **it would have caught M-1**. Two weaknesses: N-1. |
| r3 | Its M-1 line now only checks that the Reverb Return strip exists; it asserts nothing about sound. Harmless, but it reads as a check and is not one. |

### New findings

| id | finding | priority | suggested change |
|---|---|---|---|
| N-1 | **r10 (and r1) compare with whatever `origin/main` is when the test runs.** The moment this build is pushed, `origin/main` *is* this build, both tests compare it with itself and pass whatever happens, and nothing says so. The comment in the test explains `SAME_SOUND_REF`, but nobody is made to set it. Also, the only thing in the suite that guards M-1 is variant 9, and it sees M-1 only through Distortion's tiny constant offset (1.7e-5); a later tidy-up of that offset would leave M-1 unguarded. | Should | Pin the default baseline to the last release that must sound the same (`b678bf7`, or a tag), and make r1 and r10 FAIL or say "SKIPPED, nothing to compare" when the baseline is the commit under test. Give M-1 a direct guard (the live burst from `check/probe_live.py`), and take the empty line out of r3. |
| N-2 | No sign of a solo anywhere but the Mixer page (measured after a load: on Pads, nothing). With a return soloed the pads are silent there. LOG G3. | Could (Justin's decision; I would build it) | The small "Solo" marker beside the transport that G3 proposes. |
| N-3 | The pulse fades the words as well as the fill: down to about 2.7:1 in the four light Looks at its faintest. | Could | A shallower pulse (to about 80 %), or pulse the fill and keep the words solid. |
| N-4 | On a short window the held line sits over Mute and Solo (1400 x 700) or the first send knobs (390 x 667) until the page is scrolled. Reachable, and Clear is right there, but it is the row you came for. | Could | Leave; or let the line sit under the console whenever the console's foot is on screen (it already does at the page foot). |
| N-5 | Keyboard Clear drops focus to the page body; a hidden-when-idle status region may not be announced on first appearance. Not tested with a real screen reader. | Could | Move focus to the strip or the console after Clear; keep the region in the page and empty it instead of hiding it. |

### Advice on G1 to G3

- **G1** (notice for every solo): keep. A soloed pad 14 hides just as well, and one rule is easier to teach.
- **G2** (in the line under the console, held at the foot): keep; see N-4 for the one rough edge.
- **G3** (a quiet Solo marker by the transport): yes, as its own small job; it closes N-2.

### Full suite

`REPORT_BATCH=mixer-returns-recheck python3 tests/run.py`, once, nothing else running: **64 of 64 PASS**, first time, no reruns
(a1, a2, b3 included). Results in `tests/reports/mixer-returns-recheck/` (untracked, not committed).

### Not checked in this re-check

- A real screen reader, a real phone, real audio hardware, Safari or Firefox (headless Chrome at 44.1 kHz only).
- The pulse's cost on a machine with a graphics card (expected lower, not measured), and with playback running.
- Leaks and the first check's other measurements were not repeated, beyond the two live same-sound takes.
- The first check's Coulds (C-1 to C-9) were not re-examined; they were not in this batch of fixes.
- The live probes again ran on copies with one line changed so the page state could be read; the suite ran on the real files.
