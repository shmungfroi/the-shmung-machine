# EXP 0.3.41.1 Bar tidy: independent check 2 (parts 4 and 5, plus a full regression)

13 Dec 2026 · **INDEPENDENT CHECK** (not a self-check) · by one Claude Fable 5.2 agent (`claude-fable-5-2`) that built none of this batch. No other agents or models were used.

Checked: branch `input-bar-fixes` at `e75ae12`, against `main` at `fef64ca` (EXP 0.3.41 Bar, the live baseline). The first independent check (`TIDY-INDEPENDENT-CHECK.md`) covered everything up to `b6dab22`. This one covers what changed after that (part 4 by Opus, part 5 by Fable, both self-checked only) and re-runs everything as a regression, to answer one question: is the whole branch safe to publish to `main`?

The live sites could not be reached from here. Everything was run on the repo's own files, served locally with the `netlify.toml` headers, in Chrome for Testing 158 (headless). Nothing in the app was changed, committed or pushed. New files: this report, `check-tidy2-shots/` (my screenshots), `check-tidy2-run1/`, `check-tidy2-run2/` and `check-tidy2-run3/` (my suite runs). My probe scripts were kept outside the repo.

## Verdict: READY WITH SHOULDS

Parts 4 and 5 do what they say, and nothing checked earlier has regressed. Every input control behaves exactly as on `main`: my own 50-step sequence made 4,753 audio-engine calls on each build, identical at every step. Full suite, three runs: 54 of 54, 53 of 54 and 53 of 54. Every test passed in at least two of the three. The two single failures were a different test each time, neither touches what this batch changed, and neither is a fault in the build: the known flaky a2 once, and one save test once while my own probe was loading the machine (it fails the same way on `main` under load). Both passed every time when re-run alone. See "Suite".

**No Musts. One Should, in the app:** in one rare sequence Echo's line is left saying "Requesting the selected audio input…" after the microphone was refused. It needs a second Record button pressed while the browser's microphone question is still open, nothing breaks, and the bar and button beside it tell the truth. It has been in the branch since part 1 and the first check missed it. I rate it Should, not Must; the reasoning is under "Findings" so Justin can overrule it. Nine Coulds.

Two things are Justin's before "push", and neither is a defect: his answer to C15b (the tablet top bar), and a look at the phone header picture, because his "push" of 10 Dec came before part 5 changed something visible (rules 1, 5 and 6).

## Results, items 1 to 10

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | B7: refusal sentence and the Guide agree | **PASS** | Refusal sentence unchanged, word for word: "The microphone was not allowed, or the input could not be opened. Allow the microphone in your browser's site settings, tap Refresh inputs, then tap retry." (`index.html` 9179). Guide, "Input won't connect": "…allow it again in the browser's site settings, tap **Refresh inputs** in the Input bar, then tap retry (**Enable input** again)." (5984). I read every line of the app that mentions Refresh inputs, retry, site settings, allow or the microphone: no other line gives a shorter or different instruction. The other two mentions (quick start, 5738; "Mic: allow microphone access when asked", 5942) don't describe the recovery step at all. |
| 2 | HTTPS message | **PASS** | With the browser's microphone support removed (done both before the page loads and after), at 1366 Full Machine, 1366 Focus and 390: the bar shows exactly "This page can't use the microphone here. Open the Shmung Machine from its https:// link in Safari or Chrome.", once on the whole page, in the bar only. Echo's line stays on its idle line. Button reads "Permission blocked · retry", enabled, the same as `main`. Pressed again: still once. The old "Use HTTPS or localhost" sentence is gone from the app. The only "HTTPS or localhost" left is the pad editor's recording hint (5110: "Input recording requires HTTPS or localhost…"), known and out of scope: Could 3. Picture: `check-tidy2-shots/https-message-1366-garden.png`. |
| 3 | Echo's line is never stale | **PASS, with one Should** | The five sequences asked for, each at 1366 Full Machine, 1366 Focus and 390: (a) plain refusal: line back to the idle line, reason once in the bar; (b) Start delay during "Connecting…", then refused: line stays "Delay running…" and the delay is running; (c) Test sound during "Connecting…", then refused: line stays "Test sound sent…"; (d) connect: "Input active: …" reaches Echo's line, same words as `main`; (e) disconnect: "Input disconnected…", same words as `main`. Also: refused twice in a row; delay already running, then refused (back to "Delay running…", true); Stop delay pressed while connecting, then refused ("Delay stopped…", true); the browser's own refusal with no test trick; three quick presses of Enable input (one request only, the button is disabled while connecting); reload after a refusal (idle line, bar closed, no reason shown). Line never blank in any of them. **One sequence fails: Should 1.** |
| 4 | Header fix (part 5) | **PASS; C15b confirmed as the builder described it** | Phone Focus: title centre -3.00 px from the middle of the screen, `main` -3.03, at every pixel width 300 to 720 (it was -23.34 before the fix). Top bar height in Focus identical to `main` at every width 300 to 765 and at 29 widths 320 to 1920 (761, 800 and 911 included) in all ten Looks. Full Machine identical to `main` at phone widths and from 966 px, all ten Looks. Label: same words apart from the version, 9.5 px, weight 600, same spacing and colour as `main` in every Look, so its contrast is unchanged; one line, centred, whole and on screen down to 300 px. The styling added is 7 lines and touches only the version label and the title, only in Focus at 720 px and narrower. C15b: details and my view below. Test i16: honest, FAILS on `0313a42`, passes here. |
| 5 | Regression of everything checked before | **PASS** | Eight input controls, once each, by their original ids, in the bar (1366 and 390, Full Machine and Focus). Bar first on the Daybreak page, as wide as Echo, directly above it, closed on load, opens down and pushes the page by its own height, closed again after reload, nothing stored. Focus shows the bar. Show all controls opens both folds and the bar; Show essentials only closes the folds and leaves the bar (B6). Two meters with meter roles and names (Input level, Echo return level; 0 to 100); values follow the sound in steps of 10; zero work scrolled off screen, on another tab and with the page hidden. Status pill is a polite live region, written by no script during load (`main` writes it four times), once on Enable input, once on disconnect. Monitor's box matches the fields; trim label 0.0 px off its neighbours; bar text lowest 4.71:1; resting track 3.40 to 3.95:1 at 100% (2.31 to 2.61 at 125%, known); Garden at 390 passes. Numbers below. |
| 6 | Behaviour unchanged against `main` | **PASS** | My own 50-step sequence (the builders' scripts were still in `/tmp/p4probe`; I read them and wrote a longer one of my own) at 1366 Full Machine, 1366 Focus and 390: **4,753 audio-engine calls on `main` and on this build, identical at every one of the 50 steps**, all three set-ups. 38 of 50 steps identical in everything on screen and in storage; the other 12 differ only in Echo's line and the bar's reason text, all intended. Two project files saved and one re-opened: Daybreak settings identical, only the version label differs. This build run twice against itself: 50 of 50 identical, so the comparison is steady. No console errors. |
| 7 | Scope, version, service worker | **PASS** | App files that differ from `main`: `index.html` and `sw.js` only (manifest, `netlify.toml`, fonts, icons, `preview/`, `tools/`, CLAUDE.md, REVIEWS.md, USAGE.md untouched). I read every changed word: the version label (5 places in `index.html`), words (idle line, refusal, HTTPS message, four Guide lines), markup (pill, two meters, drop-down), the bar's own style block, the 7-line header rule, and the small script changes that serve those (pill written only on change, meter value, Echo's line rule). Nothing in audio, MIDI, Pads, Sequencer, Mixer, Effects, saves or meter drawing. "EXP 0.3.41.1 Bar tidy" in the page title, description, header, footer, saved project file, `sw.js` comment and cache name. Upgrade: a browser with 0.3.41 installed showed 0.3.41.1 on the very next load; the old cache was gone within 3.5 seconds, another app's cache was left alone; with the server stopped the app still opened as 0.3.41.1 with its fonts and a working bar. |
| 8 | Docs | **PASS** | The three review docs give `https://the-shmung-machine.netlify.app/` as the live link and `https://shmungfroi.github.io/the-shmung-machine/` as the identical backup; no "old manual upload" line left. `LOG.md` carries D7, D8, D9, R4 to R9, B7 closed, C15b open. `framework-v2.md` carries rows B7, C11 to C15, C15b and tests i10b, i15, i16. Small leftovers: Coulds 6 and 7. |
| 9 | Tests | **PASS** | Run 1: **54 of 54 PASS**. Run 2: 53 of 54, one failure I caused by loading the machine (not the app). Run 3, nothing else running: 53 of 54, the one failure being a2, the known flaky one (it then passed 5 times out of 5 alone). Reported separately under "Suite". All 17 input-bar tests (i1 to i16 and i10b) passed in all three runs. i10b FAILS on `313484c` ("Echo's line went from 'Delay running…' to 'Start the delay when you want echoes…'") and passes from `0313a42` on. i16 FAILS on `0313a42` ("the title's centre is -23.3 px from the centre of the screen; on main it is -3.0") and passes here. Both run on temporary copies; the working tree was never switched. |
| 10 | Anything new | **0 Must, 1 Should, 9 Coulds** | Below. |

## C15b, the tablet top bar: what I measured and how it looks

The builder's numbers are right. I measured the top bar at every pixel width from 755 to 971 in Full Machine, in all ten Looks, on `main` and on this build.

- **Garden: taller at 86 of the 205 widths** (761-763, 775-793, 796-818, 890-930). **The other nine Looks: 94 of 205** (769-779, 793-810, 813-836, 925-965), the same set in all nine.
- **How much:** one extra line of the label, 11.87 or 11.88 px (11.55 px at 925 to 965 in the nine Looks). Nothing differs below 761 or above 965.
- **iPads:** 810 px is taller in all ten Looks. 820 and 834 px are taller in nine Looks but **not in Garden**. 768 and 1024 px are not affected in any Look. (The build report says "iPads at 810, 820 and 834": true for nine Looks, only 810 in Garden. Could 1.)
- **Nothing is clipped or overlapping because of it.** At every one of those widths the label is whole, inside the top bar, on screen, clear of the title; the page doesn't scroll sideways; the title hasn't moved. The one overlap in that band (Garden's title running under the Play button, 761 to about 829 px) is on `main` too.

**Does it look bad to a person? No.** Side by side (`header-tablet-810-garden-…png`, `-810-swiss-`, `-820-dark-`, `-834-pro-`) the label takes three short lines instead of two, with "TIDY" alone on the third, and everything below sits 12 px lower. Nobody would see the 12 px without the two pictures next to each other. What a person might notice is that the tablet title corner is cramped, and it is just as cramped on `main`: a wrapped label over a two-line title in a narrow column. The longer label makes that slightly worse; it didn't cause it. I agree with the builder: leave it now, tidy the tablet top bar as its own small job later. It also goes away by itself the next time the label is as short as "EXP 0.3.41 Bar".

**The phone half is fixed and looks right** (`header-phone-390-focus-…png`, `-320-`): title back on main's spot, label centred over it on one line. Phones held sideways (568, 667 and 720 px wide) are also exactly as on `main`: there the title sits 34 px right of the middle on both builds, as the builder reported.

**Test i16 is honestly described.** It allows "main's height or exactly one label line more" only in Full Machine between 761 and 965 px, checks everything else exactly, and its result line says so: "STILL OPEN (C15b): one label line taller than main at 12 of them". Its stored heights for `main` match what I measured on `main` myself. Two small limits: Could 2.

## Findings

### Must

None.

### Should

1. **Echo's line can be left on "Requesting the selected audio input…" after a refusal, and stays there (app, `index.html` 9192 to 9195).**
   - **How:** press Enable input; while it says "Connecting…" (the browser's microphone question still open), press **Record** in a pad's editor or **Record** on the Sampler; then refuse the microphone. Those two buttons ask for the microphone by the same route, so there are now two requests waiting.
   - **What happens:** the bar shows the refusal reason and the button reads "Permission blocked · retry", both correct. Echo's line reads "Requesting the selected audio input…", which is no longer true. Pressing retry and being refused again leaves it there. It is the small grey line at the bottom of Echo. It clears on Start delay, Test sound, a successful connect or a reload. Picture: `check-tidy2-shots/finding-echo-line-stuck-on-requesting-1366-garden.png`.
   - **Why:** the second request remembers "Requesting…" as "what the line said before", so that is what gets put back.
   - **Where it came from:** part 1 (it is on `b6dab22` and `0313a42` too). On `main` the same sequence shows the refusal sentence in Echo's line. The first independent check did not find it; neither i10 nor i10b covers it.
   - **Why Should and not Must:** it is false text, which is one of the Must tests. But it needs a second Record button pressed in the few seconds the browser's question is open (on an iPhone that question blocks the page, so it can't be done there at all), no control breaks, no data is lost, and the true reason is on screen in the bar at the same moment. The first check rated a milder cousin of this (Could 1 there) a Could. If Justin reads the Must rule strictly, this is the one item that would hold the push.
   - **Fix, for whoever builds it:** when "Requesting…" is already showing, don't take it as the line to go back to. One condition, and one more case in test i10b. Not fixed here.

### Could

1. **Build report and log, one detail on iPads.** "iPads at 810, 820 and 834 px wide are in that set" (LOG R9, build report part 5): in Garden only 810 is; 820 and 834 are affected in the other nine Looks. Everything else in the builder's C15b numbers matches mine exactly.
2. **Test i16, two limits.** (a) Its widths in the open band are 761, 800, 860 and 911; it does not test an iPad width (768, 810, 820, 834). (b) It allows 11.88 px give or take 0.3; between 925 and 965 px in nine Looks the extra line measures 11.55 px, so adding one of those widths later would fail the test for the same known thing. Neither matters today.
3. **The pad editor's recording hint still says "Input recording requires HTTPS or localhost."** (5110). Same student problem as the message that was reworded; known, reported by the builder, not in scope.
4. **The new HTTPS message, two notes (both as instructed, D9).** It names Safari and Chrome, where the refusal sentence was made browser-neutral. The button beside it says "Permission blocked · retry" although nothing was blocked and retrying can't help on that page.
5. **On a phone, Monitor's box is 2 px taller than the fields beside it** (46 against 44 px at 390). Same on `main`; the C3 fix was measured on laptop. Not visible unless you look for it.
6. **USAGE.md and REVIEWS.md are behind.** USAGE.md's handover still says the first job is the independent check of 0.3.41 and that B6 is open; REVIEWS.md still says "EXP 0.3.40 Lighter live". USAGE.md gets its row when the batch is published (CLAUDE.md); worth doing both in that step.
7. **LOG "Where to restart" says no independent check of parts 4 and 5 has been run.** True until this report; needs a row (R10) and that line updated in the same step as the push.
8. **Two tests are unreliable, neither from this batch** (see "Suite"): a2 failed once in three runs with nothing else running; `b3.cold_start_light_save_keeps_kit` fails when the machine is busy, on `main` too. Until they are steadied, a red suite needs a second look before it means anything.
9. **Noticed, same on `main`, not from this batch:** at 810 px in Garden the tab names run into each other ("SAMPLING KEYBOARD" touches "SYNTH"); the title's first line runs under the Play button at 761 to about 829 px in Garden; with the delay stopped Echo's line says "Live monitoring remains available" even when the microphone has just been refused. And, decided in D9: the resting track outline softens at 125% display scale (numbers below).

## Open decisions for Justin

1. **C15b:** leave the tablet top bar 12 px taller for now (recommended), a shorter label, cut the label with "…", or tidy the tablet top bar as its own job later (recommended, later). Pictures: `check-tidy2-shots/header-tablet-*.png`, and the builder's `shots-header/BEFORE-AFTER-HEADER.png`.
2. **Should 1:** fix the stuck "Requesting…" line before publishing, or publish and fix it in the next batch? It is small either way. My view: it need not hold the push.
3. **"push":** his "push" was given on 10 Dec (D9), before part 5 changed the phone title row and before C15b was raised. Rule 1 asks for "push" for that change and rule 6 asks for a preview before a visual change goes live. One look at `header-phone-390-focus-main-above-branch-below.png` (or the builder's sheet) and a fresh "push" settles both.
4. Still his from before: paste the updated `reviews/CHATGPT-PROJECT-INSTRUCTIONS.md` into ChatGPT's project; one glance at the bar on a real laptop set to 125%.

## Not tested

- A real iPhone or iPad, real microphones, Safari and Firefox (the new message names Safari; it was not opened there), a real screen reader, a real laptop at 125% (simulated only), listening.
- The live sites (not reachable from here; nothing is published).
- A real page opened without https (simulated by removing the browser's microphone support).
- The two-requests case when the microphone is then allowed (same code as `main`; not compared).
- Display scales other than 100% and 125% this time (the first check did 110, 150 and 200%).

## Detail

### Numbers from the regression (item 5)

| what | result |
|---|---|
| Bar text contrast, ten Looks, five states (closed, open, connecting, refused, input on), 1366 px | 560 measurements, none under 4.5:1. Lowest per Look: Garden 6.25, Studio 5.22, Sky 4.71, Neon 6.58, Dark 7.99, Storm 7.87, Reggae 6.12, Primary 6.58, Swiss 5.00, Regal 7.19. (The "Connecting…" button is disabled and exempt; it measures 13:1 or better anyway.) |
| Same, Garden at 390 px | 56 measurements, lowest 6.25 |
| Resting track outline against the bar, 100% | Garden 3.70, Studio 3.95, Sky 3.62, Neon 3.57, Dark 3.70, Storm 3.59, Reggae 3.49, Primary 3.87, Swiss 3.85, Regal 3.40; phone 3.67. Same closed, open, connecting and refused |
| Resting track outline, 1366 laptop set to 125% | Garden 2.46, Studio 2.61, Sky 2.45, Neon 2.41, Dark 2.47, Storm 2.40, Reggae 2.37, Primary 2.49, Swiss 2.47, Regal 2.31. Under 3:1, as the first check found; decided in D9 (outline-only track stays). Text unaffected |
| Input trim label against Input device and Input channel | 0.0 px apart in all ten Looks, at 100% and 125% |
| Monitor's box against the fields, 1366 | same surface, edge, corner and height in all ten Looks, off and on |
| Meter work in two seconds, 1366 (delay running, fake microphone) | on screen: Input 37 picture / 21 value updates, Return 91 / 23; scrolled off, on Pads, page hidden: 0 for everything, 0 level readings |
| Meter work, 390 | at the top of the page the Return meter is below the fold and rests (0); brought into view it works (55 picture / 18 value updates) and the Input meter, now off screen, rests (0) |

### What differs from `main` in my 50-step sequence (all intended)

1. Echo's idle line (on load, with the bar opened, after reload).
2. The refusal sentence in the bar, and Echo's line no longer repeating it (plain refusal, no device, loopback device).
3. The HTTPS message in the bar, and Echo's line no longer repeating it.
4. After Start delay or Test sound during "Connecting…" and a refusal: Echo's line keeps the delay's message.
5. The version label in the saved project file.

Nothing else: button labels and states, lists, saved settings and every audio-engine call are the same.

### Suite

- Run 1 (`check-tidy2-run1/`): **54 of 54 PASS** on `e75ae12`. a2 passed. Some of my own probes were running during this run, including during the two long timing tests; everything still passed.
- Run 2 (`check-tidy2-run2/`): **53 of 54**. a2 passed. The one failure: `b3.cold_start_light_save_keeps_kit` ("sound written while playing"). I started one of my own probes (loading the app several times over) at the moment that test ran, on a two-processor machine. The test presses Play straight after loading the kit and expects the app not to have begun storing the sounds yet; the app stores them 1.5 seconds after they arrive, so a slow moment trips it. Evidence that it is the load and not the build: run alone, it passed 6 times out of 6; with the machine deliberately kept busy it failed 1 time in 4 on this build **and 1 time in 3 on a copy of `main`**. This batch changes nothing in saves or storage. It is a second load-sensitive test alongside a2, worth knowing about.
- Run 3 (`check-tidy2-run3/`), nothing else running: **53 of 54**. The save test above passed. The one failure: **a2**, the known flaky echo-picture test ("Hold is not drawn as sustained repeats"). Run alone straight afterwards it passed 5 times out of 5. It also passed in runs 1 and 2.
- So I did not get the two clean 54s the brief expected: one clean 54 and two 53s with a different, explained failure each. The 17 input-bar tests passed in all three runs. A fourth run was not made.

## What I actually ran

- `python3 tests/run.py`, the full suite, three times (above), plus the failed save test alone 6 times and under deliberate load 4 times here and 3 times on a copy of `main`, and a2 alone 5 times.
- i10 and i10b against a temporary copy of `313484c`; i10b and i16 against a temporary copy of `0313a42`.
- My own probes (all mine, kept outside the repo):
  - words and Echo's line: eleven sequences in three set-ups on this build, "Input active / disconnected" compared with `main`, the HTTPS message two ways, the browser's own refusal, and the two-requests case on `main`, `b6dab22`, `0313a42` and this build;
  - header: Focus at every pixel width 300 to 765; Focus and Full Machine at 29 widths in ten Looks (580 top bars on each build); Full Machine at every pixel width 755 to 971 in ten Looks (2,170 top bars on each build); label style, clipping, overlaps and sideways scroll at each; phones in landscape;
  - regression: structure and folds in four set-ups; meters and the status pill, watched from before the page starts, at 1366 and 390; ten Looks in five states at 100% and at 125%, and Garden at 390;
  - behaviour: the 50-step sequence on `main` and this build in three set-ups, this build twice;
  - service worker: install from `main`, upgrade to this build at the same address, then offline;
  - pixels: the build before part 5 against this build at nine sizes (identical everywhere except the phone Focus title row, where only the label and title moved).
- Reading: the whole difference from `main` in `index.html` and `sw.js`, word by word; the log, the spec, the build report parts 4 and 5, the first check, and test i16.
- Three of my own probes had mistakes that showed false failures at first; I found the cause each time, fixed the probe and re-ran it (the status-pill watch counted the page being built as a write; the meter probe at 390 expected the Return meter to work while it was below the fold; the contrast probe misread one colour format). None was a fault in the app.
