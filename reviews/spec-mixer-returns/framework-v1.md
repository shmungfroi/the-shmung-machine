# Mixer returns — framework v1

**Status, 17 Dec 2026: LIVE as EXP 0.3.42 Returns** (pushed on Justin's "Push"). Open follow-ups are in LOG.md.

16 Dec 2026. Asked for by Justin: "I think there should be mixer channels for each effect so when they are used as send they can be controlled
with master aux outputs" and then "let's do the mixer ... each effect to have its own buss ... yes it's a mixer job not external".
Audit of `main` at b678bf7 (EXP 0.3.41.1 Bar tidy) by one Claude session (claude-fable-5-2), **self-check by reading**; nothing tested, nothing built.
**Status 16 Dec 2026: built on `mixer-returns` as EXP 0.3.42 Returns (LOG R1, self-check; `tests/reports/mixer-returns/BUILD-REPORT.md`). New questions B1–B5 in the LOG.**
**Visual finish done 16 Dec 2026 (LOG R2, self-check; `tests/reports/mixer-returns/FINISH-REPORT.md`): the Returns group does fold away, from its marker (risk 1 in section 6). Waiting for Justin to look at the screenshots and for the independent check. Finish questions F1–F5 in the LOG.**
**17 Dec 2026: independent check done (LOG R3; M-1 fixed). Justin's answers D2 and D3. Fixes S-1 to S-5 built (LOG R4, self-check): the marker is a real button, a solo notice under the console, the Auto Filter line says Return, the Guide corrected, the 12-variant same-sound test is r10. Waiting for Justin to look at the screenshots and for a re-check. Questions G1–G3 in the LOG.**

## 1. What exists today (line numbers are index.html)

- Every source strip (Drum Bus, 16 pads, Sampler, Synth, Live Input) has a send to eight effects, each pre or post fader: Filter, Auto Filter,
  Distortion, Chorus, Delay, Reverb, Compression, Daybreak (9382–9396, 9468–9489).
- In the engine, each of the seven standard effects **already has its own bus**: one input that all the sends feed, the effect, then one
  return level straight into the master (6573–6606).
- Those seven return levels have no strip. They are set from the Effects page: the Mix control for Auto Filter, Distortion, Chorus, Delay and
  Reverb; fixed at full for Filter and Compression; all seven silenced by the Effects on/off switch (6720–6726).
- Only Daybreak has a return strip in the mixer (fader, pan, mute, solo, meter, and its own sends to the seven standard effects).
- The mixer shows two groups: Main (Master, Drum Bus, Sampler, Synth, Live Input, Daybreak Return) and Drums (16 pads) (9569).
- The pattern-to-WAV export builds a second copy of the same effects wiring (8127–8187). Any change must be made in both, or exports won't match what is heard.

So the idea is sound and the engine is most of the way there: the buses exist, they just have no faders.

## 2. Aim

A return strip in the mixer for each of the seven standard effects, beside Daybreak Return: fader, pan, mute, solo and meter for the wet signal
of each effect. A project saved today must sound exactly the same when opened afterwards.

## 3. Scope

In: seven return strips in a new Returns group; their audio wiring in the live engine and the WAV export; saving and loading; undo; the Guide;
the look in all ten Looks and on phones.
Out: separate physical outputs on the interface; new effects; changing any effect's sound; sends from the new returns into other effects (see M3).

## 4. Decisions (all answered 16 Dec 2026: "all yes", every recommendation; LOG D1)

- M1. Which effects get a strip? **Recommended: all seven**, in one Returns group with Daybreak Return moved into it (Main | Returns | Drums).
  One rule a student can learn: every send has a return. The alternative is only the four true send effects (Chorus, Delay, Reverb, Daybreak),
  leaving Filter, Auto Filter, Distortion and Compression as they are.
- M2. How does the new fader relate to the Mix control on the Effects page? **Recommended: keep both.** Mix stays the effect's own wet amount;
  the return fader comes after it and starts at 0 dB, so every saved project sounds identical. The alternative is one shared level shown in
  both places, which is tidier but changes the Effects page.
- M3. Should the new returns have their own sends (for example Delay's return into Reverb)? **Recommended: not in this build.** Returns sending to
  each other can form a loop that howls; it needs its own guard and its own test. Daybreak Return keeps the sends it has.
- M4. Solo. **Recommended: console behaviour.** Soloing a source still lets its effects through the returns; soloing a return plays only that
  effect's wet signal; muting a return silences that effect everywhere.
- M5. Phones (Garden Look): **Recommended:** the same sideways-scrolling mixer, with Returns after Main.
- M6. Name and order. **Recommended: EXP 0.3.42 Returns**, built now on its own branch `mixer-returns` while the Audio & MIDI commission waits
  for the probe reports. Release B (Input) would then be EXP 0.3.43 Input. This changes A4 and A6 of the Audio & MIDI log, so it needs your word.
- M7. The Effects on/off switch still silences all seven returns, as now. **Recommended: yes, unchanged.**

## 5. Test plan

- Same-sound test: one project rendered to WAV on `main` and on the build with the new strips untouched: identical.
- Each of the seven returns: fader, pan, mute and solo change only that effect's wet signal; meter moves only when that effect is fed.
- Solo rules of M4, with pads, Sampler, Synth, Live Input and Daybreak.
- WAV export matches what is heard with return faders moved.
- Save, reload, undo and redo keep every return setting; a project saved before this build loads with returns at 0 dB, centre, unmuted.
- Full existing suite (54/54); power measurement before and after, as with 0.3.40 (seven more meters on a dual-core laptop).
- Screenshots of the mixer in all ten Looks at laptop width, and the Garden Look at phone width, shown to Justin before any "push" (rule 6).

## 6. Risks

- Seven more strips make a wide mixer wider; the Returns group may want to fold away. To be judged from the preview.
- Seven more meters cost a little processor time; measured, not assumed.
- Two level controls for one effect (M2) can confuse; the Guide and the strip's label must say which is which.

## 7. Routing and size

Opus builds the wiring and strips; Fable does the visual finish and the one independent check; ChatGPT review afterwards through REVIEWS.md.
Size: M leaning L, like 0.3.41 Bar (a structure build, a finish across ten Looks, one independent check of about 320k agent tokens).
