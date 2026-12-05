# Regression results (batch-2a)

- Commit tested: `40fe141` (plus uncommitted app changes)
- Date: 2026-12-06 09:07 AEDT
- Browser: Google Chrome for Testing 158.0.8127.88, headless, driven by Playwright (`python3 tests/run.py a5.character`)
- Result: **1 of 1 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| a5.character_offsets_move_together_reset_and_undo | PASS | 3 sliders + reverse tweaked at Character 30 -> at 70 all 11 numbers moved and the tweaks rode along; Reset tweaks = pure curve; undo/redo carry the tweaks | 3s |
