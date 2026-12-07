# Independent check: crown bases and the echo move

- **Branch:** `crowns-and-echoes`
- **Commit:** 8ae754c ("EXP 0.3.39 Bases")
- **Checked by:** Claude (Fable), independent check. I did not build this change.
- **Date:** 7 Dec 2026
- **Compared with:** `origin/main` (3042aa2, EXP 0.3.38 Daybreak)

**Verdict: READY to push. No Must findings.**

## Results

| | Check | Result | Evidence |
|---|---|---|---|
| A | Nothing changed that shouldn't have | PASS, with one small extra to note (S1) | With crown picture data blanked out, the whole of `index.html` differs from main in 14 places: 5 version labels, 4 Garden crown box-size rules, the echo block removed and re-inserted word for word, 3 comments, and one spacing rule (S1). 72 crown pictures changed (8 each for Garden, Sky, Neon, Dark, Storm, Reggae, Primary, Swiss, Regal). All 8 Studio crown pictures are identical to main. The other 112 embedded pictures are identical. The look-crowns style block starts on line 3916 in both, followed by the same block. 489 ids on main, 489 here, none missing, added or duplicated. |
| B | Echo move | PASS | "Inside the echoes" is the last thing in the Echo panel, directly after the More fold and not inside it. The next panel is Transform. Canvas measures 1082 x 124 at 1440px and 342 x 124 at 390px. No page errors in any Look. |
| C | Visual | PASS, with Could notes | All ten Looks at 1440px, Garden at 390px, and Daybreak Focus in Garden. Every base matches the approved list. No clipping, no overlap with labels, crowns centred over labels. Inactive tabs greyed, active tab in colour. Studio looks the same as before. |
| D | Tools give the same result every time | PASS | `build.py` twice, `grass.py` twice, then `build.py` again on a copy: the file's checksum was identical after every run and identical to the committed file (048ce9e4...). |

Version label "EXP 0.3.39 Bases" confirmed in: page title, description, header, footer, `SHMUNG_VERSION`, `sw.js` cache name and comment, `tests/run.py` VERSION. No "0.3.38" label left in `index.html`.

## Findings

### Must
None.

### Should
- **S1. One spacing rule changed that wasn't on the list.** The gap under "Inside the echoes" went from 0 to 16px (`#tab-daybreak .exp-daybreak-view` margin). It belongs to the echo move: the picture is now last in the panel and needs room below it, and it looks right in the screenshot. Nothing else on the page is affected. Noted so Justin knows it's there; no change needed.
- **S2. Stale wording in the tooling and comments.** `tools/garden-look/grass.py` still describes itself as drawing "a bank of grass" although it now draws the leaf fans Justin chose, and two new comments in `index.html` cite "D20" for the echo move where the log has it under D21/D22. Worth tidying in the docs so the record matches. No effect on the app.

### Could
- **C1. Dark:** the lit dot row is very small at tab size (under 1px per dot) and reads as a faint dotted line rather than "lit".
- **C2. Regal:** the laurel wreath is fine and thin at tab size and reads more as a garland of beads than as leaves.
- **C3. Storm:** the unlit rain ticks on the right almost disappear against the dark bar, so the row can look lopsided on the active tab.
- **C4. Swiss:** the row of squares sits about 2px above the label. Not touching, but the tightest fit of the ten.

None of these looks cheap or machine-made. Garden's leaf fans, Sky's capital, Reggae's road case and Primary's blocks are the strongest.

## What I did not do
- I did not run the test suite (`tests/run.py`). It was running in the background, started by the builder.
- No real phones, tablets or Safari. Everything was Chrome on Linux at set window sizes.
- No sound was played. The echo picture was checked for position and size only, not for drawing while audio runs.
- Daybreak Focus was checked in Garden at desktop width only. At 390px the big Focus dome was not showing in my capture; I did not check whether main behaves the same.
- Tab bars were checked with Daybreak active and with Synth active, not every tab active in every Look.
- Sizes between 390px and 1440px were not screenshotted (one measurement at 700px only).
- All work was on a copy (`/home/claude/checkcopy2`). This report is the only file I added to the repo. Nothing was committed or pushed.
