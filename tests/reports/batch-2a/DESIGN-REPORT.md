# Batch 2a design report: A2, A3 (+E), A4, A7

Builder: Claude (Fable 5.2), designer-builder agent, 6 Dec 2026. Branch `batch-2`. Version: **EXP 0.3.35 Daybreak**.
Everything below is a **self-check** by the agent that built it. No independent check has been run yet. Nothing is on `main`.

Screenshots: `tests/reports/batch-2a/shots/` (8 files). Test results: `RESULTS.md` in this folder.

## What the Daybreak page is now

Two machines, one under the other, the same for everyone.

**Echo** ("Your sound, coming back.")
1. Enable input, Monitor, Start delay, Clear echoes, Test sound. Tempo, time signature and the two status lights sit beside the panel's name.
2. The picture: Inside the echoes.
3. The three: **Time**, **Feedback** (with Hold), **Echo level** (with the Limit light).
4. **More**: Repeat tone, Space, Auto Filter, Return level, Input set-up.

**Transform** ("Character cuts the echoes into fragments and plays them back. It sets every control in this panel.")
1. The stage name and its description, and the **Character** slider.
2. **More**: Reset tweaks and Repeatable at the top, then Transform mix, the fragment switches and every fine control.

A first-timer sees 13 working controls (plus tempo and the workspace buttons). Opening both folds shows all 59.

## Design choices and why

- **The page is two panels, not a stack of cards.** The old page had about nine bordered boxes of equal weight. Now only the two machines have a border. Inside them, things are separated by a thin rule and by space. This is what makes "which controls does Character drive?" answerable at a glance: they are the ones inside the Transform border.
- **The three are a ruled row, not three boxes.** Label, large value, control. Time is a little wider because it holds a switch and a menu.
- **"More" is one quiet bar at the foot of each machine.** It names what is inside ("Tone · Space · Auto Filter · Return level · Input set-up") so nobody has to open it to find out. The Transform bar also says "2 tweaks of yours" when you have nudged something, so a hidden tweak is never a surprise.
- **Sentence case, at least 12 px.** Inside Daybreak, labels are no longer small capitals. This follows the family design skill. *Decision for Justin:* the other seven tabs still use the small capitals, so Daybreak now reads slightly differently from them. Either the others follow in a later batch or Daybreak goes back; it is a few lines either way.
- **The eyebrows are gone** ("01 · INPUT → ECHO → EXPLORE", "DAYBREAK CHARACTER", "RUPTURE DETAIL"). The panel names do that job.
- **No accent stripe on the Character panel.** The old coloured left edge is on the skill's list of AI-look tells. The stage is shown by its name in large type and by the scale under the slider.
- **The scale under Character is ruled where the stages really change** (18, 46, 72 and 91 out of 100), and it now includes Rupture, which the old four-word scale left out. The current stage is in bold.
- **Every Look.** The layer uses only each Look's own colours (ink, paper, lines, wells, module colour), so it was not styled per Look. Garden's panel names use Poiret One like its other headings. Looked at in Garden, Swiss, Neon, Reggae and Primary. Phones only ever show Garden (the app forces it), so the phone screenshots are Garden.

### The picture (A2)

- It draws the **real sound**: one listening point that hears what goes into the delay plus the echoes coming back. Newest on the right, about 6 seconds across (4 on a phone).
- Each repeat appears when it happens and is smaller when the real echo is quieter. Nothing is predicted.
- **The numbered marks** underneath are one Time apart, counted back from "now". A sound returns each time it slides past a mark, so students can watch a bump reach mark 1 and see its echo appear on the right. Change Time and the marks move. Each mark is as strong as Feedback says that repeat should be, so the row of marks fades faster at low Feedback. On Hold they are all full strength.
- Heights use a loudness (decibel) scale, so four or five repeats stay visible instead of the second one already being a dot.
- The sound is drawn in the Look's ink colour and the marks in its accent. If the accent would be hard to see on the picture's background (yellow on pale grey in Neon), it picks the Look's other accent.
- **Fragments** get a second lane only while the fragment layer is on and Transform mix is above zero. Same clock as the echoes above; up and down is pitch; colour is forward, reversed, stutter or filtered, with a small key. At Character 0 the lane, its label and the key are not there at all.
- The old "last gesture" box became one line of words under Character ("Fragments about 513 ms long, around 40 a minute. Last one: backwards, up 7 semitones."). The repeat-tone curve moved next to the Repeat tone knobs in Echo's More and is only redrawn when a tone setting changes.
- **Squash fixed.** The canvas is now drawn at exactly the size it is shown (124 px for one lane, 236 px for two).

**Kept cheap (the A1 lesson):** one analyser reading per frame; about 30 frames a second at most; no reading of page layout per frame (size comes from a resize observer); Look colours read once and again only when the Look changes; no drawing when the tab is hidden, the Daybreak page is not showing, the picture is scrolled off screen, or nothing has changed (silence); two redraws a second when the device asks for reduced motion. The text lines beside the picture are only rewritten when their words change. The Auto Filter's moving dot now also rests while its fold is closed or the filter is off.

## Self-check against the spec

| item | acceptance | result | evidence |
|---|---|---|---|
| A2 | Display changes with the real signal | PASS | test `a2`: empty before sound, repeats after, and they move |
| A2 | Time changes the spacing | PASS | 300 ms drawn 0.30 s apart; 1200 ms drawn 1.20 s apart |
| A2 | Feedback changes the fade | PASS | second repeat ÷ first repeat height: about 0.35 at 20%, 1.0 at 80% |
| A2 | Hold shows as sustained | PASS | 5+ repeats of near-equal height after 4 s of Hold |
| A2 | No empty lanes in basic mode | PASS | one lane, 124 px, no key at Character 0; comes back to that after Character 60 |
| A2 | Squash fixed | PASS | drawn height = shown height in both modes |
| A2 | Cheap; pauses when hidden; reduced motion | PASS (part untested) | idle on another tab: tested. A1 timing 0 missed / 0 late at x1 and x4. Reduced-motion path and scrolled-off-screen pause: built, not tested by machine |
| A3 | First-timer sees only the essentials | PASS | 13 essentials + tempo/time + 3 workspace buttons, in Daybreak Focus and Full Machine |
| A3 | Every existing control still reachable | PASS | all 110 ids from 0.3.34 present; all 59 controls visible with both folds open (Free time and free Rate checked in their modes) |
| A3 | Fold state persists | PASS | open/closed survives reload, both ways; stored under `shmungDaybreakFolds` |
| A3 | Looks intentional in Garden + one other Look, laptop and phone | for Justin to judge | 8 screenshots |
| E | Echo panel and Transform panel; Character heads Transform | PASS | test `a3` checks which panel each control sits in |
| A4 | Auto Filter controls in one group with the switch, laptop and phone | PASS | test `a4` at 1280 and 390 px |
| A7 | No stage description claims to change the echoes | PASS | test `a7`: six names kept, every description is about fragments |
| kept | A1, A5, A6 still work | PASS | their tests pass; Reset tweaks and Repeatable sit at the top of Transform's More |
| version | EXP 0.3.35 Daybreak everywhere | PASS | test `b9` |

Family design checker (`check_design.py --lab shmung`): 25 PASS, 2 FAIL, 12 WARN. **Both FAILs were there before this work** and are outside it (one retired colour `#c8473b`; one browser `confirm` pop-up). Reported, not fixed.

## Things changed that you might not expect

1. **"Explore sound design" is now "Show all controls".** Same button, same id. It opens or closes both More folds at once. The two folds replace the old hide-and-reveal.
2. **Daybreak Focus no longer hides anything on the page.** It still hides the tabs and transport, as before. One layout for everyone.
3. **Return level is visible again on laptops**, inside Echo's More. Since EXP 0.3.15 it had been hidden on laptops and shown only on phones. The spec lists Return in the Echo panel, so it is back everywhere.
4. **The second Position menu is gone from view.** Auto Filter had two Position menus (a short one beside the switch, a long one in the lower strip). With everything in one unit only the full one shows. The short one still exists, hidden, so nothing that refers to it breaks.
5. **Renamed labels:** "Echo timing" → Time, "Repeats / feedback" → Feedback, "Filter movement" heading in the Guide → Auto Filter. Help text behind the "?" badges rewritten in plain words.
6. **The Guide's Daybreak section was updated to match** (new names, where things are, honest Character stages). The Guide had the same "saturated echoes" wording A7 removes. Two status messages and the Focus guide line were reworded too. Nothing else in the Guide was touched.
7. **Stage descriptions** (names unchanged):
   - Total Dawn: No fragments. You hear the echoes just as the Echo panel makes them.
   - Dawn: Now and then a long, quiet fragment of your sound plays again over the echoes.
   - Daybreak: Fragments come more often. They start to change pitch and drift between left and right.
   - Fracture: Shorter fragments, some played backwards, jump to new pitches and scatter across the speakers.
   - Rupture: Short fragments arrive in quick bursts: stuttering, gritty and thrown from side to side.
   - Collapse: As far as it goes. Tiny fragments pile up several at a time, stuttering, backwards and heavily crushed.

## What I couldn't test

- **Real microphone input.** Tests use the built-in Test sound and Chrome's fake microphone. The picture has not been watched with a voice or instrument.
- **Real phones and real slow laptops.** Phone = a 390 px Chrome window. Slow laptop = Chrome's 4× CPU slowdown. No Safari, Firefox, iPad or Chromebook.
- **Reduced motion** and **pause when scrolled off screen**: built, not machine-tested.
- **Sound.** Nothing in this work changes the audio path except one extra listening point for the picture, which is not connected to the output. I did not listen to it.
- **The seven Looks I didn't open** (Studio/pro, Storm, Ember, Dark, Regal and the default Sky): they use the same tokens, so they should follow, but they were not looked at.
- **Screens between 400 and 1100 px wide** (tablets, split windows): the rules are there, only 390 and 1280 were looked at.
- `preview/` was not updated; it still holds the older copy.

## Noticed, not changed

- Design checker FAILs that pre-date this batch: retired colour `#c8473b`; one `confirm(` call.
- The page carries many generations of stacked style rules. The new Daybreak layer overrides the old Daybreak rules rather than removing them, to keep this change contained. A clean-out would be its own job.
- Other tabs still use small capitals and eyebrows (see the decision above).
- On a first Test sound, the delay is still fading in, so the first echo is drawn (and heard) a little quiet. That is the real signal, not a drawing fault.

## Models and checks

- Built and self-checked by one Claude Fable 5.2 agent. No other model or agent was used.
- Run: the regression suite in Chrome (headless, Playwright), the family design checker, and screenshots read by the same agent.
- Not run: an independent check; any real-device test.

## Fixes after check (6 Dec 2026, decision D13)

Built by a Fable agent (self-check only; no independent check has been run on these fixes). Version stays EXP 0.3.35 Daybreak. Nothing else was changed.

| # | Should item | What changed | Result |
|---|---|---|---|
| 1 | Guide said "lower Repeats" | Troubleshooting → Squealing feedback now says "lower **Feedback** or **Echo level**" | PASS (read in the page) |
| 2 | "Character cuts the echoes" | Transform's line under the title and the Guide now say "Character cuts **your sound** into fragments and plays them back" | PASS (read in the page; test `a7` still passes) |
| 3 | Fragments faint in dark Looks | On a dark picture the fragment shapes are drawn fuller and a little taller, and old ones fade less far. Same Look colours, no glow. Light Looks are untouched. | PASS by eye in Garden and Storm (shot 1) |
| 4 | Phone Character scale had empty ticks | All five stage names show at 390 px. Collapse's stretch is too narrow for its name, so its tick runs longer and the name sits one row down. | PASS by eye (shot 2) |
| 5 | Two tests cried wolf | See below | PASS in three full runs. Suite: 36/36, 35/36, 36/36. The one failure was a different test, `a2`, which fails about one time in four with or without these fixes (RESULTS.md). Reported, not fixed. |
| 6 | Label style | Daybreak's labels are back in the app's small capitals, the same as every other tab, including the Character scale. Panel titles, "More" and the row names (Repeat tone, Space, Auto Filter…) are headings, not labels, and stay as they were. | PASS by eye (shot 3) |

**The two tests, and what they still protect**

- `b3.timing…` used to demand a fresh save after every Stop. It now makes one known change just before Stop and requires that change to be in the newest save. So "nothing is left unsaved after Stop" is checked directly, and a save that finished a moment before Stop no longer counts as a failure.
- `b3.timing…` used to fail if any slow moment overlapped a save step. It now blames saving only when the save steps inside that slow moment took 25 ms or more, and adds a new rule that no single save step may take 50 ms.
- `a1.queued…` no longer counts a hit due in the first 20 ms after Stop as "still sounding" (Stop fades over 10 ms and cuts at 18 ms). Those hits must still be cut with the fade, which is a new check. Every hit due later than 20 ms must be silenced before it starts, as before.
- Unchanged: 0 missed and 0 late hits, at normal speed and 4× slowdown.

**Screenshots** (`fix-shots/`): `1-fragments-dark-looks-garden-storm.png`, `2-phone-character-scale-390.png`, `3-daybreak-labels-1280.png`.

**Not checked:** the other dark Looks (Studio, Dark, Ember, Regal, Neon) were not opened; brightness is decided from how dark each Look's picture is, so they should follow. No real phone. Family design checker unchanged: 25 PASS, 2 FAIL, 12 WARN (the same two old FAILs).

**Side effect of going back to small capitals:** labels inside Daybreak are 10.5 px again (the family design skill asks for 12 px). That is the app's existing style on every tab, as decided in D13.

