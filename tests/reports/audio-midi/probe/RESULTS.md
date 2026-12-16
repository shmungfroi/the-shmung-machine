# Audio probe 1: test results

2026-12-16 21:47 · Chrome 158.0.8127.107 (headless, fake devices) · **12/12 passed**

Fakes stand in for the interface, the browser's channel limit and MIDI hardware. A pass here does not prove what a real Apollo, Firefox or Safari will do.

| test | result | what it showed |
|---|---|---|
| p1.loads_quiet_and_closed | PASS | page opens with no errors or pop-ups, steps 2-4 closed, family fonts and trace present, nothing fetched from elsewhere |
| p2.chrome_fake_microphone_end_to_end | PASS | Chrome's own fake microphone: devices listed, 2 channel(s) counted on the audio thread, report written |
| p3.eight_channels_tone_on_4_only | PASS | 8-channel fake: all 8 counted, tone on channel 4 arrives only as channel 4, report and meter both say 4, every request asks for processing off |
| p4.browser_caps_at_two_of_eighteen | PASS | 2-of-18 fake: says 2 arrive, the device offers 18, the exact-18 request was refused, processing still on, and warns plainly on the page |
| p5.microphone_refused | PASS | refusal: plain message with the next step, no pop-up, report still written |
| p6.no_microphone_found | PASS | no input: says so and how to retry |
| p7.midi_two_controllers | PASS | MIDI fake: two inputs and one output listed; messages counted by kind and MIDI channel per controller |
| p8.midi_not_offered | PASS | no MIDI (as in Safari): said plainly on the page and in the report |
| p9.copy_and_download | PASS | Copy puts the whole report (with the note) on the clipboard; Download saves shmung-audio-probe-chrome-20261216-2146.txt; no device identifiers in it |
| p10.input_stops_on_its_own | PASS | input ending (interface dropping out): shown on the page and recorded in the report with its time |
| p11.look_again_and_makes_no_sound | PASS | Look again re-runs cleanly; the only path to the speakers is at zero volume; earlier inputs are closed |
| p12.phone_and_laptop_layout | PASS | no sideways scroll, no text under 12 px, buttons 44 px or taller at 390px dark, 390px light, 1366px dark, 1366px light |
