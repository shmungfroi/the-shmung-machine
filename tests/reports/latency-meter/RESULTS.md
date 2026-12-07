# Regression results (latency-meter)

- Commit tested: `649972a`
- Date: 2026-12-08 07:12 AEDT
- Browser: Google Chrome for Testing 158.0.8127.88, headless, driven by Playwright (`python3 tests/run.py m1 m2 m3 m5 m6 m7 m8`)
- Result: **5 of 7 PASS**

| test | result | what it showed | time |
|---|---|---|---|
| m1.meter_pads | PASS | 20 pad hits filled the pad stats (median / slowest 5% / worst, ms): input 2.50 / 4.30 / 6.80, processing 0.20 / 0.30 / 0.40, browser audio 40.00 / 40.00 / 40.00; window keeps the last 50 | 10s |
| m2.meter_midi | PASS | fake MIDI keyboard: 12 pad notes and 8 synth notes filled their own stats; processing (ms) pads 0.45 / 1.20 / 1.20, keys 0.40 / 4.60 / 4.60 | 6s |
| m3.meter_keys | FAIL | Error: Page.evaluate: TypeError: Cannot read properties of null (reading 'click') | 5s |
| m5.meter_report_text | FAIL | Error: Page.evaluate: NotAllowedError: blocked | 7s |
| m6.meter_not_reported_honesty | PASS | no output delay from the browser: meter, fold and report say 'not reported' (the older top readout shows '≈10.0 ms', base only); MIDI with no time stamp: input delay 'not reported', processing still measured | 5s |
| m7.meter_isolation_flag | PASS | isolated server (as Netlify): yes, timer ≈0.005 ms; plain server (as GitHub Pages): no, timer ≈0.100 ms | 5s |
| m8.meter_tap_test | PASS | fake round trip: 0 ms injected read 22.72 ms (the test's own stream plumbing); 120 ms injected read +119.93 ms; 33.3 ms read +31.70 ms; silent mic: 'no click heard'; refused mic: in-page message; refused while playing | 23s |
