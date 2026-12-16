# Regression results (mixer-returns)

- Commit tested: `f673006` (plus uncommitted app changes)
- Date: 2026-12-17 04:30 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py r6 r8 r9`)
- Result: **3 of 3 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| r6.mixer_groups_laptop_and_phone | PASS | Main (5) / Returns (Daybreak + 7) / Drums (16), names, send colours, the line about the Mix (and that it matches the Effects page), Returns jump, fold from the marker (remembered on this device; Enter and Space fold without starting playback; reopened by the Returns button), no sideways spill: 1400 px, 390 px | 12s |
| r8.solo_notice | PASS | notice absent with no solo; 'Solo: Reverb Return', 'Solo: 2 returns', 'Solo: 3 channels', one pad by name; on screen at the top and foot of the page, folded too; folded marker says Solo; name opens the group and shows the strip; Clear is one undo step (undo, redo); 1.4 s pulse, off with reduced motion: 1400 px, 390 px | 14s |
| r9.guide_returns_wording | PASS | Mixer entry names the four effects with a Mix and Auto Filter's Return (checked against the words on the Effects page), says Filter and Compression have none, and covers the solo notice and the fold | 1s |
