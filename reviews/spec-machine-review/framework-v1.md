# Whole-machine review — framework v1

Item: Shmung Machine, EXP 0.3.33 Looks · Folder: reviews/spec-machine-review/ · Date: 6 Dec 2026 · Status: approved to set up (see LOG.md, D1–D4)

## Aim
An independent, honest picture of how well the Shmung Machine does its job today: does it play like an instrument, sound musical, feel like an MPC, and work for a 15-year-old in a school classroom? The output is a ranked list of what to correct before any new features.

## The vision it is judged against (Justin's words, condensed)
- An MPC in the browser, free for all his students.
- The tactility, musicality and malleable auto-quantise of famous MPC hardware; pads that feel zero-latency and play like an instrument.
- With a simple MIDI controller, close to indistinguishable from hardware.
- From his MPC 5000: the built-in synth engine, effects on the jack/XLR input, and the preset sounds.
- Born from his Year 10 unit "Other Voices", where students needed a deep, modulating delay for performance and assessment. That is Daybreak, the default view.

## Scope
In: the app at EXP 0.3.33 Looks, all sections (Daybreak, Pads, Sampler, Synth, Keyboard, Sequencer, Mixer, Effects, Guide), all Looks, laptop, iPad and phone layouts, the PWA install, and the hosting.
Out: writing fixes (Claude builds after Justin approves the register), and any judgement of the separate Garden of Earthly Sounds.

## Areas (each gets PASS / FAIL / QUERY findings)
1. Feel and latency
2. Musicality: quantise, swing, timing, sound quality, presets
3. MPC-likeness, including MIDI controllers
4. Daybreak and the shared live input
5. Workflow and discoverability for a 15-year-old
6. Design and beauty; does it look AI-made?
7. Reliability: saving, export, browsers, iPad and phone, school laptops, PWA install
8. Accessibility
9. Classroom use: assessment, sharing work, privacy
10. Long-term viability, including a possible App Store release and the hosting choice

## Evidence rules
Every finding names its basis: LIVE APP, SCREENSHOT, REPO or DESCRIPTION. Audio feel, latency and MIDI can rarely be tested by ChatGPT, so those findings will often be QUERY. Claude's register then checks each one against the code, and Justin's own playing settles the rest.

## Test plan for the review itself
- Claude checks every ChatGPT finding against the code (and the live app where possible) and gives a verdict with evidence.
- Justin tests on his own laptop, iPhone 15 Pro Max and a MIDI controller for anything marked QUERY that needs hands and ears.
- Nothing is fixed until Justin approves the register.

## Open questions (in LOG.md)
- Q1: Which link is the canonical student link, GitHub Pages or Netlify? The review gathers evidence for this decision (area 10).
