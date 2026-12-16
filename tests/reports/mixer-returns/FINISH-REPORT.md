# EXP 0.3.42 Returns — visual finish report

16–17 Dec 2026. Branch `mixer-returns`. Done by one Fable agent (claude-fable-5-2) on top of the Opus build at 2ef28f9
(`BUILD-REPORT.md`). Every check below is a **self-check** by the agent that made the changes. No independent check has been run,
no other model or agent was used, and nothing was pushed to `main`. Rule 6 still applies: Justin looks at the screenshots before any push.

## What changed, in plain words

1. **The eight return strips now look like one family, and unlike the sources.** Source strips keep their bright colour cap along
   the top. Return strips (Daybreak included) have no cap and sit on a slightly quieter surface taken from each Look's own palette.
   Each effect's send colour stays, with restraint, on the small bar beside the name, the balance ring and the fader. Across the
   console you now see three different things: Main (capped), Returns (calm), Drums (capped).
2. **No name is cut short.** Before, four of the eight read "Daybreak Ret…", "Auto Filter Re…", "Distortion Ret…" and
   "Compression …". The strip now shows the effect's name ("Reverb") with "Return" under it. The full name ("Reverb Return") is
   still in the tooltip and is what a screen reader says.
3. **Everything lines up.** The old three- and four-line subtitles ("Wet signal from every Compression send") pushed each strip's
   knob, fader and buttons to a different height. With one word under each name, all eight strips share the same lines.
4. **One plain line says where the fader sits**, directly under Mute and Solo, at 12 px (the builder's was 9.6 px, at the bottom of
   the strip):
   - Auto Filter, Distortion, Chorus, Delay, Reverb: "This fader comes after the Reverb Mix on the Effects page."
   - Filter, Compression: "Filter has no Mix of its own. This fader sets how much you hear."
   The builder's line said "After the Filter Mix on the Effects page" for all seven, but **Filter and Compression have no Mix
   control on the Effects page**, so that line pointed at a knob that isn't there. Test r6 now checks the line against the
   Effects page itself. The same sentence is in the strip's tooltip.
5. **The Returns group folds away** (decision below).
6. **The overview wraps properly** (decision below), and "10-strip view" now reads **"13 strips, 16 pads"**.

Not changed: the audio engine, routing, solo logic, what is saved, the Guide, `preview/`, `probe/`, `tools/`, fonts, icons. No new
colours: the return surface is a mix of two colours each Look already has, the note text a mix of each Look's own muted and ink
colours, and the fold's dot uses the existing Mute red and Solo yellow.

## The fold decision: yes, a quiet one

The mixer went from 22 strips to 29. At 1400 px you see Main and about four returns; the pads are further away than they were.
The overview's Drums button already jumps there, but a producer expects to be able to put the returns away (Ableton Live has the
same switch), and a student who never touches a return shouldn't have to scroll past eight of them.

- **Tap the Returns marker** (the tall label at the left of the group; it now carries a small arrow) and the eight strips fold
  away, leaving the marker. Tap again to open. It also works from the keyboard (Tab to it, Enter or Space).
- The overview's **Returns** button opens the group if it is folded, then scrolls to it.
- **A hidden mute is a trap**, so a folded marker shows a small red dot if any return is muted, or a yellow dot if any is on solo,
  and its tooltip says how many ("Show the 8 return strips (1 muted)").
- The fold is remembered **on the device only** (`shmungMixerReturnsFolded` in the browser's storage, beside the Look and the
  dismissed tip). It is never written into a project or a project file. There was no existing per-device store for mixer layout
  to reuse. Default: **open**, on every screen size, phones included (Daybreak Return and its sends were always visible on phones).
- Folding changes nothing you hear. A muted or soloed return stays muted or soloed.

## The overview decision

Five boxes in one row needed about 1300 px. Below that the builder's fifth column left "Drums" alone on a second row.

| width | now |
|---|---|
| over 1180 px | one row: Master, Performance, Returns, Drums, then the three facts |
| 901 to 1180 px | the four buttons in one row (Master narrower), the three facts in a row beneath |
| 900 px and under | two by two (Master, Performance / Returns, Drums), the facts beneath |
| phone layout | unchanged: four buttons in one row, names only |

Screenshots: `shots/before-sheet-overview.png` and `shots/after-sheet-overview.png` (900, 1000, 1180 and 1400 px, top to bottom).

## Per-Look notes

Screenshots in `tests/reports/mixer-returns/shots/`: `before-*` (the build at 2ef28f9) and `after-*`, for each Look at 1400 x 900
(`-main` is the console at its start, `-returns` after the Returns button), states for Garden, Swiss and Neon (`-states`: Delay
Return muted, Reverb Return on solo; `-folded`), Garden at 390 x 844, and the overview at four widths. Contact sheets:
`after-sheet-1400-main.png`, `after-sheet-1400-returns.png` (and the `before-` pair), `sheet-390-before-then-after.png`.
All of them were looked at. Text contrast was measured on the Reverb Return strip in each Look.

| Look | return surface against source strips | the line about the Mix (12 px) | notes |
|---|---|---|---|
| Garden | a shade deeper black; the missing cap does most of the work | 9.6:1 | phone layout uses this Look |
| Studio Encoder | a step darker | 8.5:1 | |
| Sky Glasshouse | very close to the source grey (this Look's two colours are nearly the same); the missing cap carries it | 7.1:1 | with the Look's plain muted colour the line measured 4.3:1, so the note text was made stronger in every Look |
| Neon Marquee | pale lilac-grey against white: the strongest difference of the ten | 9.5:1 | |
| Dark Arch | a step darker | 11.6:1 | |
| Storm Lancet | a step darker | 11.5:1 | |
| Reggae Speaker | deeper green | 9.9:1 | |
| Primary Bauhaus | warmer, slightly darker cream | 9.5:1 | |
| Swiss Grid | slightly darker paper | 8.6:1 | |
| Regal Crown | deeper purple | 10.7:1 | |

In every Look the new strips pick up that Look's strip border, fader well, meter, knob, Mute and Solo styles (they use the same
markup as the existing strips), and no name is cut short (measured: 0 of 8 in each Look). No Look gives mixer strips a crown or a
base, so there was none to inherit.

Phone (Garden, 390 px): the Returns group scrolls sideways with the rest; "Compression" and "Auto Filter" fit the 84 px strip;
the line about the Mix wraps to five or six short lines with nothing clipped; no sideways page scroll (r6). The Returns marker is
36 px wide on phones (the other two stay 22 px) because it is now something you tap; it runs the full height of the console.

## Design checker (self-check)

`check_design.py index.html --lab shmung`: **25 PASS, 2 FAIL, 12 WARN**. The same run on `main` (b678bf7) gives the same 25, 2
and 12; the only lines that differ are the two that quote the version name. **Nothing new.**

Already on `main` (not fixed, per the brief):
- FAIL: retired colour `#c8473b` once. FAIL: one browser `confirm` call.
- WARN: no shared-layer marker; other fonts named in font stacks; 349 colours outside the family (the Looks and pads); 149
  gradients; no number-diamond trace; no `light-dark()` pairs; a 42 px button height; text sizes under 12 px (8 to 11.5 px);
  no print rules; no brand line; capitals in the version line; glassy blur panels.

What this pass added is 12 px or more, has no gradient, blur, glow, emoji or letter-spaced capitals. The existing strips' own
small labels (9 to 11.5 px, and the capitalised line under each name) are as they were on `main`; the new "Return" line under
each name uses that existing style so the returns match the other strips.

## Power check (self-check)

Tool: `tests/tools/measure_mixer.py` (new; the same clocks as `measure_picture.py` from the 0.3.40 work: Chrome's own task, script
and layout time). Steps, identical for both: load the 808 kit, a one-bar pattern on pads 1 to 4, play, open the Mixer, measure 8
seconds. Three runs per setting, twice over, median shown (the six single runs in brackets). `main` is origin/main b678bf7
unpacked from git. Machine: this cloud test machine, headless Chrome with no graphics card, so the absolute figures are far
higher than a real laptop's; only the difference means anything.

| | `main` (22 strips) | this build (29 strips) | this build, Returns folded |
|---|---|---|---|
| Laptop, main thread busy | 49.3 % and 50.1 % (46.9–57.7) | 54.4 % and 54.3 % (45.2–58.8) | 55.4 % and 53.1 % (50.7–60.5) |
| Laptop, of which script | 10.3 % and 11.4 % | 11.2 % and 11.0 % | 8.9 % and 9.0 % |
| Laptop, frames a second | 60 | 60 | 60 |
| Laptop, meter reads a second | 1405 | 1820 | 1820 |
| Slowed 4x, main thread busy | 82.3 % and 82.2 % | 83.9 % and 81.9 % | 87.0 % and 86.4 % |
| Slowed 4x, frames a second | 23 and 20 | 17 and 18 | 19 and 18 |

- **Cost of the seven new meters: about 4 to 5 points of main-thread time at full speed** (roughly 50 % to 54 %), with the frame
  rate unchanged at 60. The single runs overlap (the spread within one setting is about 10 points), so read it as "small and
  real", not as an exact figure. Slowed 4x the page was already near its limit on `main` (82 %); the build draws about 3 fewer
  frames a second there.
- **Meters for a folded group do not stop**, and neither do meters for strips scrolled out of view. That is how the app already
  behaves on `main`: while the Mixer page is open, every strip's meter is read and written every frame, on screen or not (on any
  other page, or with the tab hidden, the loop does nothing). Folding saves about 2 points of script time (hidden strips are not
  laid out), which is inside the noise of the busy figure. Not re-engineered, per the brief; raised as LOG F5.
- Not measured: a real dual-core laptop or a phone. The `perf-daybreak` work measured Daybreak, not the Mixer, so there is no
  earlier Mixer figure to compare with.

## Tests (self-check)

- `tests/run.py` **r6** updated, because the visible text changed and the fold is new: it now expects the short name with the
  full name in the tooltip, "Return" under it, the new line about the Mix (and checks that line against whether the Effects page
  really has a Mix control for that effect), and it folds the group from the marker, checks the eight strips are hidden and the
  rest are not, that the marker reports "1 muted", that the fold is remembered on a fresh page, that Enter opens it, and that the
  overview's Returns button reopens it and brings it into view, at 1400 px and 390 px. No other test changed.
- Full suite, `REPORT_BATCH=mixer-returns python3 tests/run.py`: **61 of 61 PASS**, run twice (`RESULTS.md` in this folder).
  The first run (61/61) was before the last change (a stronger colour for the line about the Mix, one CSS value); the second run
  (61/61) is on the final file. No test needed a rerun; a1, a2 and b3 passed first time in both. The suite takes about 35 minutes
  on this machine.

## What I did not do

- No independent check (the build method's next step), and Justin has not yet seen the screenshots.
- No measurement on real hardware; no real phone.
- The Guide was not touched. It does not mention the fold, and its line "It comes after the effect's Mix on the Effects page" is
  not quite true for Filter and Compression (LOG F4).
- Meters for folded or off-screen strips were not made to stop (LOG F5).
- Slimmer return strips (they have no sends, so they could be narrower) were considered and left: Mute and Solo side by side
  need the width, and it would have meant ten Looks of new fader and meter sizes for about 170 px saved. The fold does that job.
- A "go to this effect" link on each return strip (the send pop-up already has "Open effect") would be useful but is a new
  control, not a finish; not added.
- `USAGE.md` has no new row: a row is added when a batch is published.

## Noticed, not fixed

- **Tapping a strip's name ("focus this channel") shows nothing** in the Looks tried (Garden, Swiss, Neon): the strip gets its
  `inspected` class but the ring it is meant to draw is overridden. Same on source strips; on `main` too.
- **Source strips don't line up with each other**: Master and Live Input have three lines under the name, Drum Bus, Sampler and
  Synth two, so their knobs and faders sit a few pixels apart. On `main` too. The returns now line up with the two-line strips.
- **Daybreak Return and Delay Return are both blue** (the strip colour for Daybreak is the Look's blue; Daybreak's *send* colour
  is a pink, `#c06f91`). Existing colours, left alone; easy to tell apart by name, less so by colour.
- The existing strips' small text is 9 to 11.5 px in every Look, under the family's 12 px floor (the checker's standing WARN).
- The three group markers are letter-spaced capitals turned on their side (existing; left as they are so the three match).
- The overview's facts box ("13 strips, 16 pads · 8 sends per source · Tap a send for Pre/Post") is three chips in a wide box at
  1180 px and under; it reads as filler there. A candidate for removal or for folding into the line under the console.
- `tests/run.py` writes its results to `tests/reports/batch-2a/` unless `REPORT_BATCH` is set, so a targeted run without it
  overwrites an old batch's results (I did this once and restored the file from git).

---

# Fixes after the independent check

17 Dec 2026. Built by the same Fable agent (claude-fable-5-2) that did the visual finish, on top of d183075 (the coordinator's M-1
fix; `descriptorAudible` not touched here). Approved by Justin: S-1, S-2 and S-4 (LOG D2: "1 yes, fold. 2 yes, have some soirt of
solo button thqt flashes or is notiuceable. … 4 fix the guide."), then S-3 and S-5 (LOG D3: "3 rename to return", "5 yes.").
Every check here is a **self-check**. No independent re-check of these fixes has been run. Nothing was pushed to `main`.
UI layer, tests and docs only: no change to the engine, routing, the solo rules or what is saved.

Where this section and the earlier ones disagree (the Auto Filter line, the marker being a `div`, the 8 px solo dot, "the Guide
was not touched"), this section is the current one.

## What was built

**S-1. Space on the Returns marker no longer starts or stops playback.** The marker is now a real button (it was a `div` acting
as one). Space and Enter on it fold and unfold, nothing else; `aria-expanded` follows. Its look was compared with the Drums
marker in all ten Looks by reading 17 style values from the page: identical in every Look (the only difference is the 36 px
width on phones, which is deliberate). Space still plays and stops everywhere else (r6 checks both).

**S-2. A solo notice you can't miss.**
- **What it is:** while anything is on solo, a button appears at the right of the line under the console (the line with "Live
  level, Pre-fader send…"). It is in the Look's own Solo colour, the same as a lit Solo button, and says what is soloed in
  words: "Solo: Reverb Return"; two or more returns, "Solo: 2 returns"; pads, "Solo: 3 pads"; a mixture, "Solo: 3 channels".
  Beside it is a plain **Clear** button.
- **Always on screen:** while a solo is on, that line stays at the foot of the screen (above the tab bar on a phone) however
  the page is scrolled, so the notice is visible whether you are looking at Main, Returns or pad 16. With no solo the line sits
  where it always did. Nothing jumps when a solo is pressed, because the line was already there. On a phone the three hints
  in that line give way to the notice while a solo is on (there isn't room for both), and come back afterwards.
- **What tapping does:** the name finds the strip: it opens the Returns group if it is folded and scrolls the soloed strip into
  view (the first one, if several). **Clear** switches every solo off, by the same steps as pressing each Solo button, as one
  undo step ("Undo solo clear" brings them all back; Redo clears again). It marks the project as changed, as a Solo press does.
- **The pulse:** a slow fade between full and about 60 % strength, 1.4 seconds a cycle. Pure CSS on opacity: no timer, no
  script, no layout, no glow or blur. It stops, and the button stays solid, for anyone whose device asks for reduced motion.
- **Folded group:** the folded Returns marker now shows the word **Solo** on the Solo colour, pulsing, with the marker's border
  in the same colour, in place of the 8 px yellow dot. (A hidden *mute* keeps its red dot; not in scope.)
- **Every solo, not only returns** (my choice, LOG G1): the code that lists what is soloed is the same for every strip, and a
  soloed pad 14 hides off screen just as a soloed return does. One rule is easier to learn than "sometimes there is a notice".
- **Not auto-opening the group** when a project loads with a return on solo (my choice): the notice names the return and is
  always on screen, the marker says Solo, and one tap on the name opens the group. Opening it unasked would undo a choice
  the student made on that device, and would have meant touching the loading code.
- **Swiss Grid:** that Look's lit Solo button is white on mustard (about 2.6:1). That is too faint for a sentence, so in Swiss
  the notice and the folded tag use the Look's ink colour on the same mustard. The Solo buttons themselves are unchanged.

**S-3. Auto Filter's strip uses the knob's real name.** It now reads "This fader comes after the Auto Filter Return on the
Effects page." The Effects page knob was not renamed. Test r6 now reads the word printed beside each effect's knob on the
Effects page (not the knob's internal id) and builds the expected line from it, so the two cannot drift apart again. Checked
while there: Distortion, Chorus, Delay and Reverb do print "Mix"; Auto Filter prints "Return"; Filter and Compression have no
such knob.

**S-4. The Guide's Mixer entry** now says:
- "…Distortion, Chorus, Delay and Reverb also have a **Mix** on the Effects page, and Auto Filter has a **Return** knob there;
  the return fader comes after it, so both turn that effect up or down. Filter and Compression have neither, so their return
  fader is the only level."
- "…Solo a return to hear only that effect: every dry sound goes quiet. Mute a return to take that effect out of everything.
  While anything is on solo, a yellow **Solo** button pulses under the console and names it. Tap the name to find the strip, or
  **Clear** to switch every solo off."
- New line: "Tap the tall **Returns** label to fold the return strips away, and again to bring them back; the **Returns**
  button above the console opens them too. Folding changes nothing you hear. A folded label shows **Solo** if a hidden return
  is on solo, and a red dot if one is muted."

**S-5. The twelve-variant same-sound test is in the suite** as `r10.same_sound_twelve_variants` (r8 and r9 were already taken by
the solo notice and the Guide). It is the checker's probe in the suite's style, and needs nothing outside the repo: it unpacks
`origin/main` from git as r1 does, makes the project by driving `main`, saves it there, and exports twelve variants of that file
on `main` and on this build. It names any variant that differs and fails. r1 is unchanged; the checker's script is still in
`check/`.
- **Tolerance, and one departure from the brief:** the rule is "no further from `main` than `main` is from itself". Taken
  literally that rule is unreliable: `main` exported twice sometimes differs by exactly 0 and sometimes by 2.5e-7, by chance (in
  my runs variant 3 once gave "main twice: 0" beside a build difference of 2.4e-7, and variant 7 did the same in another). So the
  allowance is the larger of `main`-against-itself and 2e-6 (about -114 dB, the floor r1 already uses). M-1 measured 1.7e-5, so
  it would have been caught.
- **Baseline:** whatever `origin/main` is when the test runs. After a release that changes the sound on purpose, pin it to the
  last release that should sound the same: `SAME_SOUND_REF=<commit or tag> python3 tests/run.py r1 r10` (the comment above the
  test says so; the same variable pins r1).
- **Time:** about 2 minutes (116 s alone on this machine).
- **Limit:** exports only. The checker's live-engine probe (`check/probe_live.py`) is not in the suite.

## Tests (self-check)

- Return tests, `REPORT_BATCH=mixer-returns python3 tests/run.py r`: **9 of 9** when run on their own (r1 to r9, before r10 was added); r10 alone 1 of 1; **10 of 10** (r1 to r10) inside the full run below.
  - r6 (updated): marker is a real button; Enter and Space fold and unfold with the transport staying stopped and focus staying on
    the marker; Space still plays and stops elsewhere; each strip's line matches the word on the Effects page.
  - r8 (new): the notice is absent with no solo; says "Solo: Reverb Return", "Solo: 2 returns", "Solo: 3 channels" and a single pad
    by name; is whole on screen at the top and the foot of the page; stays when the group is folded, and the folded marker says
    Solo; the name opens the group and shows the strip; Clear, Undo and Redo; pulse 1.4 s, off under reduced motion; at 1400 px
    and 390 px; no pop-ups, no console errors, nothing starts playing.
  - r9 (new): the Guide's wording, checked against the words on the Effects page.
  - r10 (new): the twelve variants.
- Full suite, once, at the end, `REPORT_BATCH=mixer-returns python3 tests/run.py`: **64 of 64 PASS**, first time, no reruns (the 61 from before plus r8, r9 and r10; about 40 minutes on this machine) (`RESULTS.md`).
- The coordinator's same-sound check, `check/probe_same_sound.py /tmp/main . /tmp/ss-after.json`, run on the final app file.
  Largest sample difference, this build against `main` (in brackets, `main` against itself in the same run):

  | variant | difference |
  |---|---|
  | 1 as saved | 2.53e-7 (2.68e-7) |
  | 2 pre-fader sends, sources pulled down | 2.42e-7 (2.42e-7) |
  | 3 Effects switched off | 2.38e-7 (0) |
  | 4 pad 1 soloed | 2.53e-7 (2.53e-7) |
  | 5 Drum Bus soloed | 2.53e-7 (2.46e-7) |
  | 6 Synth soloed | 2.53e-7 (0) |
  | 7 Drum Bus muted | 2.53e-7 (2.53e-7) |
  | 8 Daybreak delay running | 2.46e-7 (2.53e-7) |
  | 9 as 8, Daybreak Return soloed | 0 (0) |
  | 10 as 8, Daybreak Return muted | 2.53e-7 (2.68e-7) |
  | 11 as 8, empty Sampler soloed | 0 (0) |
  | 12 Mix values at 0 and 100 % | 2.53e-7 (2.53e-7) |

  All twelve are the same sound: every figure is at the level two exports of one project differ by (about -132 dB). Same
  lengths, no console errors. Where the bracket is 0, `main` happened to repeat itself exactly in that run; see the tolerance
  note above.
- Design checker: 25 PASS, 2 FAIL, 12 WARN, the same lines as before these fixes and as on `main`.
- Not re-measured: power. The pulse is a CSS opacity animation and the notice is redrawn only when the mixer is redrawn (a Solo
  press, undo, opening the page), so nothing was added to the per-frame meter loop.

## Screenshots for Justin (rule 6)

In `tests/reports/mixer-returns/shots/`, all with Reverb Return on solo. The pulse was caught at different points of its fade,
so the button's strength varies from shot to shot.
- `solo-garden-1400.png`: Garden, laptop, group open. The soloed strip is off to the right; the notice is at the bottom right.
- `solo-garden-1400-folded.png`: the same, folded: the marker says Solo.
- `solo-garden-1400-page-top.png`: scrolled to the top of the page: the line has come up to the foot of the screen.
- `solo-sheet-390.png`: the phone: open, folded, and at the top of the page (singles: `solo-garden-390*.png`).
- `solo-sheet-looks.png`: all ten Looks (singles: `solo-<look>-1400.png`).
- The `after-*` shots and sheets were retaken, so they show the Auto Filter line as it is now.

## Proposed, not built

- **A cue outside the Mixer (LOG G3).** With a return on solo, the Pads, Sequencer and other pages give no sign of why only an
  effect is heard. A small, quiet "Solo" marker in the top bar beside the transport (same colour, no pulse, tap to open the
  Mixer) would cover it, and would sit naturally beside the play position. Out of the approved scope, so not built.
- A console idiom worth considering later: the Master strip has a dead, greyed Solo button. It could become the "solo clear"
  light, as on a studio desk.

## Noticed, not fixed

- Swiss Grid's lit Solo button is white on mustard, about 2.6:1 (on `main` too).
- While a solo is on and the page is scrolled up, the line at the foot of the screen covers the bottom 40 to 50 px of the strips
  (the lowest row of send knobs, or "Edit pad" on a phone) until you scroll a little. It is the price of "always on screen".
- A hidden mute in a folded group is still only an 8 px red dot (the independent check's S-2 was about solo).
- Still open from the check: C-1 to C-9.
