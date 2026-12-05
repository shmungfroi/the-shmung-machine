# Review 1 — correction register

**Item:** Whole-machine review of function and efficacy, Shmung Machine EXP 0.3.33 Looks
**Review checked:** `REVIEW-1-chatgpt.md` (ChatGPT, 6 Dec 2026)
**Date:** 6 Dec 2026
**Checked by:** Claude (Opus agent), code check only — no audio, MIDI or device tests. Self-check of ChatGPT's findings against `index.html`, `sw.js`, `netlify.toml` and `manifest.webmanifest` on branch `reviews-setup`. The live app was not opened.
**Status:** WAITING FOR JUSTIN

Line numbers are for `index.html` unless another file is named. ChatGPT's line numbers were mostly right (within a line or two).

Claude found two problems ChatGPT missed. They are added at the end of the table as **C1** and **C2**.

---

## Summary

**Rows:** 117 (ChatGPT's 115 findings plus Claude's C1 and C2)

| verdict | count |
|---|---|
| Accept (no change): a PASS that is simply true, or a question the code settled with nothing to fix | 44 |
| Accept: a real issue, or a question still open until tested | 60 |
| Accept in part | 13 |
| Already addressed | 0 |
| Contested | 0 |

| priority | count |
|---|---|
| Must | 8 rows (7 fixes: F7.17 is fixed by C1) |
| Should | 15 |
| Could | 16 |
| Test first (priority set after Justin's test) | 33 |
| — (no change, or fixed by another row) | 45 |

**The Musts (all are about losing work or students using the wrong version):**
C1 live recording doesn't count as a change · C2 opening a save replaces your work without warning · F7.3 autosave pauses while playing · F7.4 failed autosaves are silent · F7.9 browser storage can be wiped and nothing nudges a download · F9.5 shared devices: saves overwrite each other · F10.5 Netlify serves an old version.

**Where ChatGPT's FAIL was too strong** (kept as Accept in part): F5.2 (the Sampler tab label is a naming choice, not a fault), F7.13 (no offline copy is a deliberate design choice), F10.2 (the size of the file is a long-term risk, not a fault students see). F10.10 repeats F7.14 and F7.15, so three of the FAILs are one fix.

---

## Register

Verdicts: **Accept** · **Accept in part** · **Already addressed** · **Contested**. "Accept (no change)" means a PASS that is true. Priority: **Must / Should / Could**, "Test first" (the code can't settle it), or "—" (nothing to do).

### 1. Feel and latency

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F1.1 | Low-latency audio foundations | PASS | Accept (no change) | 6053: the audio engine asks the browser for its fastest setting. 5989: Daybreak's input runs on a separate audio thread. | None | — | no |
| F1.2 | Pads feel zero-latency | QUERY | Accept | 4544–4551: a "Latency details" panel on Pads shows the browser's delay, the input delay and the app's own processing time. The code can't measure what you hear. | None until tested | Test first | yes: tap pads on laptop and iPhone, note the Latency details numbers, judge the feel |
| F1.3 | Several fingers at once | QUERY | Accept | 6352–6360: each finger is tracked separately and there's no four-finger limit. "4-touch ready" (4530) is only a label. | None until tested | Test first | yes: four-finger rolls on iPhone and iPad |
| F1.4 | MIDI notes in | PASS | Accept (no change) | 9215 turns MIDI on; 9228 handles note on and note off. | None | — | no |
| F1.5 | Double or missed hits | QUERY | Accept | 6355: a second press from the same finger is ignored, which prevents doubles. Missed hits can only be found by playing. | None until tested | Test first | yes: fast repeats and flams on touch and MIDI |
| F1.6 | Velocity and choke | QUERY | Accept in part | 6386: on-screen pads always play at full level. 9234: MIDI pads do respond to how hard you hit. 7075 and the help text at 4923: live-recorded hits are always written as "Medium", however hard they were played. | Record the strength each hit was played at (nearest of Soft / Medium / Hard) | Should | no |
| F1.7 | Sound starting on iPhone | QUERY | Accept | The 0.3.21 notes (lines 63–66) describe the iPhone fix. 6054: the engine now starts inside the same tap. | None until tested | Test first | yes: iPhone 15 Pro Max, first tap, silent switch on |

### 2. Musicality

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F2.1 | Malleable auto-quantise | FAIL | Accept in part | Right that there's no quantise setting under any name (searched quantise, snap, grid, timing, nudge, humanise). But live recording isn't free timing: 7073 and 7089 force every hit onto a 16th step, and they **round down**, not to the nearest step. So a hit played slightly ahead of the beat lands one step early. That's a correction. The adjustable strength is a separate feature. Note that keeping human timing would need the sequencer to store finer positions than 16th steps, which is a larger build. | Batch 1: round each hit to the nearest step. Batch 2: a quantise-strength choice (see Decision 2). | Should (correction) / Should (feature) | yes: record a beat played slightly ahead of the click, then look for hits a step early |
| F2.2 | Swing | PASS | Accept (no change) | 4906–4907: a swing slider and an 8th or 16th grid. | None | — | no |
| F2.3 | Sequencer timing | PASS | Accept (no change) | 9571–9585: notes are booked 0.1 s ahead on the audio clock (5626). | None | — | no |
| F2.4 | Timing under heavy load | QUERY | Accept | 9575–9579: if the timer runs more than 50 ms late, the sequencer jumps to where it should be and skips the late steps. That keeps it in time but can drop hits on slow laptops. | None until tested | Test first | yes: school laptop, Daybreak on, pattern playing; listen for dropped hits |
| F2.5 | Zero-crossing slice snapping | PASS | Accept (no change) | 4691 and 5655: on by default. | None | — | no |
| F2.6 | Sound quality | QUERY | Accept | Needs ears | None until tested | Test first | yes: pitch samples across octaves, listen for clicks and clipping |
| F2.7 | Three drum kits | PASS | Accept (no change) | 4534–4538: 707, 808 and 909-inspired kits, made in the browser (6517). | None | — | no |
| F2.8 | Presets are musical | QUERY | Accept | Needs ears | None until tested | Test first | yes: audition the kits, synth patches and Daybreak settings |
| F2.9 | Tempo range | QUERY | Accept | Range settled by F2.10. Changing tempo while playing still needs a listen. | None | Test first | yes: change tempo during playback |
| F2.10 | Tempo 40–220 BPM | PASS | Accept (no change) | 4386, 5075 | None | — | no |
| F2.11 | Swing on 8ths or 16ths | PASS | Accept (no change) | 4907 | None | — | no |

### 3. MPC-likeness

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F3.1 | 16 pads and a full-screen mode | PASS | Accept (no change) | 4543, guide 5493 | None | — | no |
| F3.2 | Pad banks | QUERY | Accept | Settled by the code: one bank of 16 pads only. The pad number is always held to 1–16 (for example 5836). | Add banks A–D (feature) | Could | no |
| F3.3 | Full Level | PASS | Accept in part | "Full Level" at 4530 is a fixed badge, not a switch. On-screen pads are always full level (6386), and MIDI is always velocity-sensitive, so you can't turn it on or off. | Either make it a real on/off switch (applies to MIDI too) or drop the badge | Could | no |
| F3.4 | Note Repeat | QUERY | Accept | Settled by the code: there's no note repeat anywhere. | Add note repeat (hold a pad for repeats in time, at a rate you choose) | Should | no |
| F3.5 | 16 Levels | QUERY | Accept | Settled by the code: not present. | Add 16 Levels (one sound spread across the pads by pitch or level) | Could | no |
| F3.6 | Choke groups | PASS | Accept (no change) | 4593: four groups. 7120: a hit stops the other pads in its group. | None | — | no |
| F3.7 | Independent sampler | PASS | Accept (no change) | 4740–4773 | None | — | no |
| F3.8 | Sample to pads | PASS | Accept (no change) | 4750–4761, 7265 | None | — | no |
| F3.9 | Step and live recording | PASS | Accept (no change) | 4923, 9392. See F2.1 for how live hits are placed. | None here | — | no |
| F3.10 | Patterns and song mode | QUERY | Accept | Settled by the code: one pattern per project, 1 to 32 bars long (4905, guide 5402). There are no pattern slots, no chaining and no song mode. | Add pattern slots and a simple song chain (feature) | Could | no |
| F3.11 | Built-in synth | PASS | Accept (no change) | 7439–7449, 9240–9251 | None | — | no |
| F3.12 | MIDI velocity | PASS | Accept in part | Velocity is used when you play (9229–9241) but thrown away when live-recording (see F1.6). | Fix with F1.6 | Should | no |
| F3.13 | MIDI pad mapping | FAIL | Accept | 9233: note 36 is pad 1 up to note 51 for pad 16, and every other note wraps round (note 52 plays pad 1 again). There's no MIDI learn. Many pad controllers send 36–51 by default, so common ones may just work. | Add "tap a pad, hit a controller pad" learning, with a saved map | Should | yes: do your controller's pads land on pads 1–16 in order? |
| F3.14 | MIDI device choice | FAIL | Accept | 9216 takes the first MIDI input it finds. When devices change, it quietly switches to the first one and the MIDI button's name isn't updated. Extra risk: on Chromebooks a virtual "MIDI Through" port is often listed first, so the real controller would be ignored. | Let the student pick the device. Ignore "Through" ports. Keep the button name current. | Should | yes: two devices, unplug and replug, and a Chromebook if possible |
| F3.15 | MIDI clock | FAIL | Accept | 9228–9251: handles notes, pitch bend and one knob (filter, controller 74) only. No clock, no start or stop, no sustain pedal. | Add clock and start/stop in and out (feature) | Could | no |
| F3.16 | Feels like hardware with a controller | QUERY | Accept | Guide 5496: Web MIDI doesn't work in Safari on iPhone or iPad, so this is a laptop (Chrome or Edge) test. | None until tested | Test first | yes: full play test with your controller in Chrome |

### 4. Daybreak and the shared live input

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F4.1 | Separate delay controls | PASS | Accept (no change) | 5119–5137: tempo-synced and free time, feedback, echo level, hold | None | — | no |
| F4.2 | Depth of modulation | PASS | Accept (no change) | 5142–5176 auto-filter, saved at 7928–7953 | None | — | no |
| F4.3 | Controlling one parameter at a time | QUERY | Accept | Code clue: Character never touches delay time, feedback, echo level or the filters. It moves 13 "transform" settings instead (see F4.4). So the trouble is most likely in the transform layer. | Decide after the test (see F4.4) | Test first | yes: Character at 0, move each control alone, then note which ones feel unclear |
| F4.4 | What Character changes | QUERY | Accept | Settled by the code (8392). Moving Character rewrites: fragments on or off, transform mix, fragment length, density, scatter, pitch variation, stereo width, colour, reverse, shred, crush, ring mod and burst count. A setting you've set by hand is kept and the readout says "Custom", with a button to release it (9696–9705). But Character still raises the fragment loudness (8624) and the burst count (8781) even for settings you've set by hand, which is a hidden interaction. | Show which controls Character is moving and which you've fixed by hand. Make the hidden loudness and burst changes respect hand-set values. | Should | yes: same as F4.3 |
| F4.5 | Performance controls | PASS | Accept (no change) | 5084–5085, 5131–5138 | None | — | no |
| F4.6 | Input device and channel | PASS | Accept (no change) | 5097–5111 | None | — | no |
| F4.7 | Raw input (no speech processing) | PASS | Accept (no change) | 8666: echo cancelling, noise suppression and auto-gain are all off. | None | — | no |
| F4.8 | Feedback safety | PASS | Accept (no change) | 5083 monitor switch, 5111 input safety, guide 5492 | None | — | no |
| F4.9 | Permissions and switching inputs | QUERY | Accept | 8660–8667 has the handling. Behaviour needs a live test. | None until tested | Test first | yes: refuse then allow the mic; swap mic and interface mid-performance |
| F4.10 | One input shared by everything | QUERY | Accept | 7224 and 7280: pad and sampler capture both take from the shared dry input. | None until tested | Test first | yes: Daybreak running while capturing to a pad |
| F4.11 | Live-input monitoring delay | QUERY | Accept | Needs ears | None until tested | Test first | yes: clap into the mic with headphones on, judge the delay |
| F4.12 | Fit for assessment | QUERY | Accept | Classroom question | None until tested | Test first | yes: class trial |
| F4.13 | Captures the dry input | PASS | Accept (no change) | 7224 | None | — | no |

### 5. Workflow and discoverability

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F5.1 | Kit loading | PASS | Accept (no change) | 4532–4541 | None | — | no |
| F5.2 | Finding the Sampler | FAIL | Accept in part | The tab reads "Sampling keyboard" on laptops (4465) and "Keys" on phones (3670). Slicing to pads is on the Pads tab, not the sampler. The discoverability point is fair, but nothing is broken: it's a naming choice, so FAIL is too strong. | Name the tab "Sampler" on every screen size. Add a pointer from Sampler to slicing in Pads. (Preview first.) | Should | no |
| F5.3 | Editing and slicing visible | PASS | Accept (no change) | 4599–4696 | None | — | no |
| F5.4 | Beginner Guide | PASS | Accept (no change) | 5273–5284 | None | — | no |
| F5.5 | Guide tab | PASS | Accept (no change) | 4470 | None | — | no |
| F5.6 | Guide search usefulness | QUERY | Accept | Search exists (F5.11). Whether it's useful is a test. | None until tested | Test first | yes: search sample, chop, save, silence, microphone |
| F5.7 | Wording for beginners | QUERY | Accept | 4740–4773 uses terms like "independent state" and "transfers create snapshots" | None until tested | Test first | yes: class trial |
| F5.8 | Daybreak as the first view | QUERY | Accept | 4463 and 5064: Daybreak is the default tab | Your call (Decision 8) | Test first | no |
| F5.9 | Loading a kit wipes the pads | QUERY | Accept in part | Settled by the code: there's no "are you sure?" (9327, 6509). But a kit load is one step of Undo ("Undo Load drum kit", 6510 and 6540), and Undo lasts only until reload. | Ask before replacing pads that hold the student's own samples | Should | no |
| F5.10 | Students without help | QUERY | Accept | Observation needed | None until tested | Test first | yes: class trial |
| F5.11 | Guide search exists | PASS | Accept (no change) | 5265 | None | — | no |

### 6. Design and beauty

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F6.1 | Bespoke Garden motifs | PASS | Accept (no change) | 3608 onward | None | — | no |
| F6.2 | Consistency across Looks | QUERY | Accept | 3883 onward | None until judged | Test first | yes: your eyes |
| F6.3 | Generic gradients | QUERY | Accept | 688–698, 1642–1646 | None until judged | Test first | yes: your eyes |
| F6.4 | Card layout in Sampler | QUERY | Accept | 4744–4773 | None until judged | Test first | yes: your eyes |
| F6.5 | No filler wording | PASS | Accept (no change) | 5273–5296 | None | — | no |
| F6.6 | Readability | QUERY | Accept | Small labels, for example 0.63 rem at 2433 | None until judged | Test first | yes: projector and phone |
| F6.7 | Phones locked to Garden | QUERY | Accept | Settled by the code: this is deliberate (10385, guide 5495). The saved Look is kept for the computer. | Your call (Decision 5) | — | no |
| F6.8 | Overall beauty | QUERY | Accept | Needs eyes | None until judged | Test first | yes: your eyes |

### 7. Reliability

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F7.1 | Named saves | PASS | Accept (no change) | 9869–9898 | None | — | no |
| F7.2 | Rolling autosave | PASS | Accept in part | True (9875, 9900), but autosave only runs when the project is marked as changed, and live recording never marks it (C1). | Fix with C1 | — (fixed by C1) | no |
| F7.3 | Autosave pauses during playback | FAIL | Accept | 9877: no autosave while the sequencer runs or the master recorder is on. Switching apps or tabs while playing also skips the save (9901). The "save after stopping" is wired to the Stop button only (9903), not the space bar (9624). A student who loops a pattern for 20 minutes has 20 minutes unsaved. | Keep autosaving while playing without audible glitches (or at least at the end of each loop). Also save after a space-bar stop. | Must | yes, after the fix: no audio hiccups on a school laptop |
| F7.4 | Failed autosave is silent | FAIL | Accept | 9878: errors go only to the hidden developer console. The status line still says "Autosave on". | Show a clear message and turn the status line into a warning ("Autosave failed: download your project file") | Must | no |
| F7.5 | Closing suddenly | QUERY | Accept | Saves when the page is hidden, but not while playing (9877, 9901). The "unsaved changes" warning on closing (9904) appears on computers only; iPhone and iPad skip it. | Covered by F7.3 | Test first | yes: close the iPhone tab mid-loop and reopen |
| F7.6 | Everything is saved | PASS | Accept (no change) | 7882–7960: pads with audio, sampler, synth, all bars, effects, mixer, Daybreak including hand-set values | None | — | no |
| F7.7 | Project file export | PASS | Accept (no change) | 8084–8089, 9301–9306 | None (file name: see F9.1) | — | no |
| F7.8 | Moving a project between devices | QUERY | Accept | 7966–8081. Only project format 1 is accepted (7968). | None until tested | Test first | yes: save a file on the laptop, open it on another device |
| F7.9 | Browser storage can be wiped | FAIL | Accept in part | Browsers can delete site data, so this risk can't be removed. But the app never asks the browser to keep its storage permanent, and nothing prompts students to download a project file. Only the Guide mentions it (5523). | Ask the browser to keep the app's storage. Prompt "Download your project file" at sensible moments (for example after 10 minutes of work, or on stop). | Must | no |
| F7.10 | WAV export | PASS | Accept (no change) | 4396, 5520–5521 | None | — | no |
| F7.11 | WAV matches what you heard | QUERY | Accept | Needs ears | None until tested | Test first | yes: export a swung pattern with Daybreak on and compare |
| F7.12 | App install registered | PASS | Accept (no change) | 10022 | None | — | no |
| F7.13 | No offline use | FAIL | Accept in part | True (sw.js keeps no copy), but deliberate: it keeps every student on the newest version. A design choice, not a fault. | Your call (Decision 6) | Could | no |
| F7.14 | Project files say 0.3.13.1 | FAIL | Accept | 7896 | Make the project file carry the real version | Should | no |
| F7.15 | Page description says 0.3.13.1 | FAIL | Accept | 252, against the title at 2441 and the on-screen label at 4365 and 5574 | Update the description to match | Should | no |
| F7.16 | Browsers and devices | QUERY | Accept | Needs devices | None until tested | Test first | yes: see the test list |
| F7.17 | Every edit counts as a change | QUERY | Accept | Settled by the code: no. See C1. | Fix with C1 | Must (via C1) | no |

### 8. Accessibility

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F8.1 | Focus outlines | PASS | Accept (no change) | 835–840, 1396 | None | — | no |
| F8.2 | Control names for screen readers | PASS | Accept (no change) | About 100 labels across the file | None | — | no |
| F8.3 | Playing from the computer keyboard | PASS | Accept in part | Letter keys play the sampler and synth only (9207–9208). The drum pads can't be played from the keyboard. Space bar is play/stop (9624). | Add keyboard keys for the 16 pads | Could | no |
| F8.4 | Keyboard-only use | QUERY | Accept | Not testable from code | None until tested | Could | no |
| F8.5 | Waveform editing by keyboard | QUERY | Accept | 6877–6879: partial | None until tested | Could | no |
| F8.6 | Screen readers | QUERY | Accept | Needs VoiceOver | None until tested | Could | no |
| F8.7 | Contrast in each Look | QUERY | Accept | Needs a contrast check per Look | None until tested | Could | no |
| F8.8 | Step strength shown by colour only | QUERY | Accept in part | Screen readers and the hover tip give Soft / Medium / Hard (7618). On screen, colour is the only cue. | Add a second cue (for example the bar's height or a dot count) | Could | no |
| F8.9 | Reduced motion | PASS | Accept in part | Only one reduced-motion rule in the whole app (3593, the Garden background) | Cover the other animations | Could | no |
| F8.10 | Small text and touch targets | QUERY | Accept | 2433: 0.63 rem text | None until judged | Test first | yes: with F6.6 |
| F8.11 | Guide search field size | PASS | Accept (no change) | 3739–3741 | None | — | no |

### 9. Classroom use

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F9.1 | Hand in an editable project | PASS | Accept (no change) | Works. Note: every download is named "other_voices_sound_lab.ovslab" (8087), so a teacher collecting files gets 30 with the same name. | Name the file with the project name and the date | Should | no |
| F9.2 | Hand in audio | PASS | Accept (no change) | 5520–5521 | None | — | no |
| F9.3 | Teacher hears the same thing | QUERY | Accept | Same as F7.8 | None until tested | Test first | yes: with F7.8 |
| F9.4 | Shows musical understanding | QUERY | Accept | A teaching question, not code | None | Test first | yes: class trial |
| F9.5 | Shared devices | FAIL | Accept | One store for everyone on the same browser profile (8094). Worse than ChatGPT found: a named save with a name that already exists silently replaces the old one (9870, 9895). "Save locally" is a single slot the next student overwrites (8102). The "Restore it" bar offers the previous user's autosave to whoever opens the app next (9907). | Ask before replacing a save of the same name. Retire or fold in the single "Save locally" slot. Show a hint to start each save name with your student code. (See Decision 4.) | Must | no |
| F9.6 | Save names may hold real names | QUERY | Accept | 9895: free text, suggested name "Shmung <date>" | Prompt to "use your student code, not your name" | Should | no |
| F9.7 | Audio stays on the device | PASS | Accept (no change) | 7217–7230, 7882–7905 | None | — | no |
| F9.8 | Tracking or sending data | QUERY | Accept (no change) | Settled by the code: the app makes no network requests at all. No analytics, no beacons, no web addresses other than the standard SVG label, and the fonts are local files. GitHub Pages keeps ordinary visit logs. | None | — | no |
| F9.9 | Locked-down school devices | QUERY | Accept | Needs a school device | None until tested | Test first | yes: one school laptop |
| F9.10 | Making music within five minutes | QUERY | Accept | Classroom question | None until tested | Test first | yes: class trial |
| F9.11 | Recovering on their own | QUERY | Accept | 5523–5536. A failed autosave can't be recognised today (F7.4). | Covered by F7.4 | Test first | yes: class trial |

### 10. Long-term viability

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| F10.1 | One-file app | PASS | Accept (no change) | — | None | — | no |
| F10.2 | Hard to maintain | FAIL | Accept in part | Real (10,637 lines with layers of style overrides added release by release), but it's a long-term risk, not a fault students see. A rewrite isn't justified. | Add automated checks first (F10.3). Later, consider building the one file from separate parts. | Could | no |
| F10.3 | Guards against old bugs coming back | QUERY | Accept | Settled by the code: the repo has no automated tests or checks. `tools/` holds only Look-making scripts. | Add a small automatic check run before each push: app loads, sound starts, sequencer plays, save and open round trip | Should | no |
| F10.4 | GitHub Pages as the home | PASS | Accept (no change) | Serves 0.3.33 | None | — | no |
| F10.5 | Two public versions | FAIL | Accept | Netlify serves 0.3.13.1 (LOG Q1 evidence). Extra: browser saves belong to one web address, so work saved on the Netlify site can't be seen on the GitHub link, and the other way round. | After Decision 1: retire or re-link Netlify. If retiring, first show a notice there telling students to download their project files. | Must | no |
| F10.6 | Cross-origin isolation and latency | QUERY | Accept (no change) | Confirmed: the app doesn't use the shared memory those settings unlock, so they'd give no latency gain today. They aren't live on Netlify anyway (LOG Q1). | None (feeds Decision 1) | — | no |
| F10.7 | Hosting cost | QUERY | Accept (no change) | Static files only, so GitHub Pages is free | None | — | no |
| F10.8 | Depends on browser features | QUERY | Accept | Web Audio, audio recording, the browser's database, mic access and Web MIDI (not on iPhone or iPad, guide 5496) | Make the test list below a standing check sheet | Could | no |
| F10.9 | App Store | QUERY | Accept | Nothing built | Park until the browser version is solid | Could | no |
| F10.10 | Version labels disagree | FAIL | Accept | The same issue as F7.14 and F7.15 (252, 7896) | Fix with F7.14 and F7.15 | Should | no |

### Claude's additional findings (missed by ChatGPT)

| id | finding (short) | ChatGPT said | verdict | evidence | proposed change | priority | Justin's hands-on test? |
|---|---|---|---|---|---|---|---|
| C1 | Live recording doesn't count as a change | (not raised) | Accept | The project is marked "changed" only when a labelled control is used (5833, 5840). Notes recorded live from pads, MIDI or the computer keyboard (7071, 7083) never mark it. Pressing Record and Play doesn't either. So a beat recorded live, then stopped, isn't autosaved, and there's no "unsaved changes" warning, unless the student happens to touch another control. | Mark the project as changed whenever a note is recorded, a sample is captured, or a pattern changes in any way | Must | yes: record a beat with pads only, stop with space, wait 40 s, reload. Is it offered back? |
| C2 | Opening a save replaces your work without warning | (not raised) | Accept | Opening a save (9889), loading a project file (9303–9305) or "Load local" (8111) replaces the current work straight away. It then marks the project "clean", so the last session's recovery offer is also withdrawn. The only confirmation in the whole app is for deleting a save (9898). | If there are unsaved changes, ask "Save first, discard, or cancel?" before opening anything | Must | no |

---

## Proposed fix order

**Batch 1: corrections (protect work, fix wrong labels)**
1. C1: mark live-recorded notes and captures as changes.
2. C2: ask before opening a save or file over unsaved work.
3. F7.3: keep autosaving while playing; also save after a space-bar stop.
4. F7.4: show failed autosaves clearly.
5. F9.5: ask before overwriting a save of the same name; retire the single "Save locally" slot.
6. F7.9 and F9.6: ask the browser to keep storage; prompt students to download project files; hint to use a student code in save names.
7. F2.1 (correction part): live hits go to the nearest step, not the one before.
8. F1.6 and F3.12: live-recorded hits keep their strength.
9. F7.14, F7.15 and F10.10: one version label everywhere.
10. F10.5: Netlify notice, then retire or re-link (hosting change, after Decision 1).

**Batch 2: features nearest the vision**
1. F2.1: quantise strength (per Decision 2).
2. F3.14 and F3.13: choose the MIDI device, ignore "Through" ports, learn the pad map.
3. F4.4: show what Character moves; respect hand-set values fully.
4. F3.4: note repeat.
5. F5.2: "Sampler" tab name on every screen size (preview first).
6. F5.9: ask before a kit replaces the student's own samples.
7. F9.1: project files named after the project and the date.
8. F10.3: automatic smoke check before each push.

**Batch 3: Could**
Pad banks (F3.2), 16 Levels (F3.5), pattern slots and song chain (F3.10), MIDI clock (F3.15), a Full Level switch (F3.3), pad keys on the computer keyboard (F8.3), more reduced-motion coverage (F8.9), a non-colour step cue (F8.8), offline copy (F7.13, if chosen), building from parts (F10.2).

---

## Justin's hands-on test list

1. **Live record and reload** (laptop): arm Live Record, press Play, tap a beat on the pads only, stop with the space bar, wait 40 seconds, reload. Is your beat offered back? (C1, F7.3)
2. **Early hits** (laptop): record a beat while playing slightly ahead of the click. Do any hits land one step early? (F2.1)
3. **Pad feel** (laptop and iPhone): tap pads, open "Latency details" under the pads, note the numbers, and say whether it feels instant. (F1.2)
4. **iPhone sound** (iPhone 15 Pro Max): first tap makes sound, with the silent switch on. Then Daybreak with the mic and wired headphones: is the echo delay acceptable? (F1.7, F4.11)
5. **Rolls** (iPhone, and iPad if you have one): four-finger rolls and fast repeats on one pad. Any missed or doubled hits? (F1.3, F1.5)
6. **MIDI controller** (laptop, Chrome): click MIDI. Do your pads land on 1–16 in order? Does it respond to how hard you hit? Unplug and replug: does it still work, and does the button still show the right name? (F3.13, F3.14, F3.16)
7. **Daybreak controls**: set Character to 0 and move each control on its own. Then move Character and note what changes. Write down which controls feel hard to control. (F4.3, F4.4)
8. **Inputs**: refuse the mic, then allow it. Swap from the built-in mic to your interface while Daybreak is running. (F4.9, F4.10)
9. **Slow laptop** (a school laptop if possible): play a pattern with Daybreak on. Listen for dropped hits. (F2.4, F9.9)
10. **WAV export**: export a swung pattern with Daybreak on and compare it with what you heard. (F7.11)
11. **Moving a project**: save a project file on the laptop and open it on another device. Same sound? (F7.8, F9.3)
12. **Eyes**: Guide search for sample, chop, save, silence and microphone. Then look at each Look on the projector: is the small text readable, and does anything look AI-made? (F5.6, F6.2–F6.8, F8.10)

---

## Decisions for Justin

1. **Canonical link (Q1).** Claude recommends GitHub Pages as the one student link. The latency settings Netlify was chosen for give no benefit to the app as it is built today (F10.6). Should Netlify be (a) retired, with a notice telling students to download their project files and use the GitHub link, or (b) re-linked to the repo as a test site?
2. **How deep should quantise go?** (a) Just fix the rounding and keep a strict grid. (b) Add Off / Gentle / Strict when recording. (c) Go MPC-deep: a strength %, swing-aware, and re-quantise after recording. (b) and (c) need the sequencer to store timing finer than 16th steps, which is a bigger build.
3. **Autosave while playing.** Allow saving during playback, with a small risk of an audio hiccup on slow laptops? Or save only at the end of each loop?
4. **Shared devices.** Do students share browser profiles on school machines? If so: a warning only, a student-code prefix on every save, or an "always download your file at the end" routine?
5. **Looks on phones.** Keep phones locked to Garden, or allow every Look?
6. **Offline.** Keep "always the newest version, needs internet", or add an offline copy (with the risk of students running an old version)?
7. **MPC feature order after the corrections.** Which first: note repeat, MIDI device choice and mapping, pad banks, pattern chaining, 16 Levels, MIDI clock?
8. **First view.** Keep Daybreak as the default view, or open on Pads (perhaps per class)?
