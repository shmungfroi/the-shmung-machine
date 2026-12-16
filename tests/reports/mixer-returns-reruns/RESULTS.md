# Regression results (mixer-returns-reruns)

- Commit tested: `f64bc5a`
- Date: 2026-12-16 23:15 AEDT
- Browser: Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright (`python3 tests/run.py a1 r3 r4`)
- Result: **4 of 4 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| a1.no_missed_or_late_hits_slow_machine_daybreak | PASS | x1: 966/966 steps over 3 runs, 0 missed, 0 late, min slack 55.0 ms, worst timer gap 57 ms; x4: 970/970 steps over 3 runs, 0 missed, 0 late, min slack 46.29 ms, worst timer gap 193.8 ms | 323s |
| a1.queued_hits_stop_choke_and_tempo_change | PASS | Stop silenced 7 queued hits; 6 choke pairs cut on time; 3 tempo changes, no doubled hits | 25s |
| r3.solo_rules | PASS | pad 1 solo keeps its reverb return; a muted return stays silent under a pad solo; Reverb Return solo plays only the reverb; two return solos play both effects; pad solo + Reverb Return solo; Drum Bus solo keeps both returns (solo-safe); Daybreak Return solo silences the effect returns (each within 8e-06); live Reverb Return solo matches its export (residual 0.060, level +0.06 dB) | 30s |
| r4.export_matches_live_with_returns_moved | PASS | Reverb -9 dB L40, Delay muted: residual 0.064, level +0.06 dB; Delay -6 dB, Reverb muted: residual 0.023, level -0.00 dB; both at rest: residual 0.029, level +0.00 dB (allowed 0.2 and 0.5 dB: live hits start between samples, the export's on them) | 34s |

## A1 timing detail (Daybreak running, autosave every 2 s, live MIDI recording)

| run | CPU | steps played / expected | missed | late | min slack | median slack | worst gap between scheduler runs | gaps over 100 ms | long frames | longest frame |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 180.18 ms | 48.9 ms | 0 | 0 | 0 ms |
| 2 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 179.89 ms | 56 ms | 0 | 0 | 0 ms |
| 3 | x1 | 322 / 322 | 0 | 0 | 55.0 ms | 180.45 ms | 57 ms | 0 | 0 | 0 ms |
| 4 | x4 | 323 / 323 | 0 | 0 | 55.0 ms | 181.01 ms | 123.7 ms | 15 | 12 | 115.5 ms |
| 5 | x4 | 324 / 324 | 0 | 0 | 46.29 ms | 197.0 ms | 152.3 ms | 4 | 14 | 111.1 ms |
| 6 | x4 | 323 / 323 | 0 | 0 | 46.29 ms | 191.81 ms | 193.8 ms | 14 | 20 | 100.7 ms |
