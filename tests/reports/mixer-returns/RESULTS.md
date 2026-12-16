# Regression results (mixer-returns)

- Commit tested: `37977b8`
- Date: 2026-12-17 04:36 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py r10`)
- Result: **1 of 1 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| r10.same_sound_twelve_variants | PASS | against origin/main b678bf7 (its project file has mixer keys daybreakReturn, drumBus, live, master, sampler, synth): largest sample difference per variant: 1 as saved 2.5e-07 (main twice 2.4e-07); 2 pre-fader sends, sources pulled down 2.4e-07 (main twice 2.4e-07); 3 Effects switched off 2.4e-07 (main twice 2.4e-07); 4 pad 1 soloed 2.5e-07 (main twice 2.5e-07); 5 Drum Bus soloed 2.5e-07 (main twice 2.5e-07); 6 Synth soloed 2.5e-07 (main twice 2.5e-07); 7 Drum Bus muted 2.5e-07 (main twice 0); 8 Daybreak delay running 2.5e-07 (main twice 2.5e-07); 9 Daybreak running, Daybreak Return soloed 0 (main twice 0); 10 Daybreak running, Daybreak Return muted 2.5e-07 (main twice 2.5e-07); 11 Daybreak running, empty Sampler soloed 0 (main twice 0); 12 Mix values at 0 and 100% 2.5e-07 (main twice 2.5e-07) | 116s |
