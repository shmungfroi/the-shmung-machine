I'd give this to Claude using its **strongest available coding and reasoning model, with maximum reasoning effort**, and have ChatGPT independently review the implementation afterwards.

Paste the following directly into Claude.

---

# SHMUNG MACHINE — Professional Audio & MIDI Integration

## Commission

Act as the lead software architect and senior audio DSP engineer for Shmung Machine.

Use the strongest available reasoning and coding models. Where available, employ specialist subagents for independent investigation of audio architecture, MIDI implementation, browser compatibility and regression testing.

Repository: `shmungfroi/the-shmung-machine`

Read the existing architecture, development history, review registers and applicable governance documents before commencing. Preserve existing functionality and avoid duplicating implemented capabilities.

## 1. Commercial and artistic context

Shmung Machine is being developed as an internationally distributed musical instrument for musicians, producers, performers, educators and experimental sound artists.

It must support a journey from casual mobile experimentation to professional studio production.

Our development philosophy is to release early, respond to genuine market demand and maintain exceptional musicality, reliability and aesthetic integrity.

This commission establishes professional hardware connectivity while preserving the immediacy and simplicity of the existing instrument.

## 2. Immediate acceptance case

My personal studio comprises:

- MacBook Pro 2019, Intel i5, 16 GB RAM
- macOS Sequoia
- Universal Audio Apollo Silverface Thunderbolt
- UAD-2 Satellite QUAD Thunderbolt
- UAD Console
- AKG C414 connected to Apollo microphone input 4
- Beyerdynamic M88
- Shure SM58
- Moog Sub 37 CV
- Akai MPK49
- Ableton Push 2
- Ableton Live 12
- iPhone and iPad

The primary acceptance test is:

**AKG C414 → Apollo Input 4 → Shmung Machine → Daybreak → master recording → WAV file.**

I should be able to accomplish this without physically reconnecting my microphone or unnecessarily changing my existing studio configuration.

## 3. Preliminary technical finding

ChatGPT identified the following current audio acquisition preference in `index.html`:

```javascript
channelCount: { ideal: 2 }
```

The existing channel selector appears to support up to eight channels, although audio acquisition may expose fewer.

Independently verify this finding.

Investigate browser, operating system and driver restrictions before designing the solution. Simply increasing the requested channel count is insufficient without establishing what channels are actually delivered and whether their identities are preserved.

## 4. Professional audio integration

Develop a comprehensive, hardware-agnostic audio device management architecture.

### Device management

- Enumerate available audio input devices.
- Enumerate supported audio output devices.
- Identify connected interfaces by their reported names.
- Support device selection and switching.
- Detect connection and disconnection.
- Restore previously selected devices where possible.
- Recover gracefully after sleep, wake and hardware reconnection.
- Support browser and operating system permission management.

### Channel management

- Detect actual available channel counts.
- Request multichannel streams where supported.
- Preserve discrete channel identity.
- Allow individual mono channel selection.
- Allow arbitrary stereo pair selection where supported.
- Avoid unintentional downmixing and duplication.
- Provide independent channel metering.
- Clearly distinguish between physical hardware channels, driver routing and browser-exposed channels.

### Audio configuration

Provide meaningful information about:

- Sample rate.
- Available input and output channels.
- Estimated and measured latency where supported.
- Audio context status.
- Actual granted capture settings.
- Audio processing constraints.
- Device permissions.
- Recording format.

Disable automatic gain control, noise suppression and echo cancellation for musical input where supported, and verify the settings actually granted.

### Monitoring and routing

Support:

- Dry monitoring.
- Processed monitoring.
- Dry/wet balance.
- Input trim.
- Clear peak and clipping indicators.
- External interface direct-monitoring workflows.
- Feedback prevention.
- Appropriate behaviour when changing devices.
- Reliable routing into Daybreak, sampler, pads, mixer and master recorder.

Preserve existing audio safeguards and musical behaviour.

## 5. Recording and export

Audit and improve the existing recording architecture.

Establish reliable recording of:

- Dry microphone and instrument input.
- Processed input.
- Daybreak echoes and transformations.
- Pads.
- Sampler.
- Synthesiser.
- Sequencer.
- Complete master output.

Investigate and implement where practical:

- Stereo WAV recording.
- 24-bit and 32-bit float export options.
- Simultaneous dry and processed recording.
- Recording recovery.
- Long-recording memory management.
- Accurate recording duration.
- Preservation of effect tails.
- Meaningful file naming.

Ensure exported files accurately represent the selected signal path.

## 6. Universal MIDI architecture

Audit existing MIDI implementation and establish a scalable MIDI management system.

### Core functionality

- Enumerate MIDI inputs and outputs.
- Select individual devices.
- Support multiple simultaneous devices.
- Select MIDI channels.
- Handle connection and disconnection.
- Preserve device assignments.
- Prevent stuck notes.
- Provide MIDI activity indicators.
- Provide an accessible MIDI panic function.

### Musical functionality

Support where technically appropriate:

- Note on/off.
- Velocity.
- Configurable velocity curves.
- Pitch bend.
- Modulation.
- Sustain.
- Aftertouch.
- Continuous controllers.
- Program changes.
- External MIDI clock.
- Transport start, stop and continue.
- External hardware sequencing.

### MIDI Learn

Develop an intuitive MIDI Learn system allowing users to assign physical controls to Shmung parameters.

Include:

- Daybreak controls.
- Character.
- Feedback.
- Delay time.
- Filters.
- Effects.
- Mixer levels.
- Pan.
- Synthesiser parameters.
- Transport.
- Pads.
- Performance controls.

Support persistent mappings, assignment removal, conflict detection, parameter ranges, inversion and appropriate pickup behaviour to prevent sudden parameter jumps.

Investigate controller profiles for the Akai MPK49, Moog Sub 37 and Ableton Push 2. Clearly distinguish standard MIDI support from proprietary hardware integration.

## 7. User interface and aesthetic integrity

Create a dedicated **Audio & MIDI** configuration environment.

Preserve the established Shmung Machine and Garden of Earthly Sounds visual language.

- Warm black.
- Gold architectural detailing.
- Ivory typography.
- Jewel-coloured module identities.
- Existing Outfit and Poiret One typography.
- Existing Looks.
- Consistent controls and interaction behaviour.

Keep the default experience simple enough for a first-time phone user.

Use progressive disclosure for advanced professional settings.

Do not clutter the performance environment.

A user should be able to open Shmung and make music immediately without configuring professional hardware.

## 8. Platform compatibility

Investigate and document actual capabilities across:

| Platform | Browser |
|---|---|
| macOS Intel | Chrome, Safari, Firefox |
| macOS Apple Silicon | Chrome, Safari, Firefox |
| Windows | Chrome, Edge, Firefox |
| iPhone | Safari and available browsers |
| iPad | Safari and available browsers |
| Android | Chrome |
| Chromebook | Chrome |

Consult current official documentation and relevant specifications.

Investigate:

- Web Audio API.
- Web MIDI API.
- MediaDevices.
- MediaStreamConstraints.
- AudioWorklet.
- AudioContext output device selection.
- Core Audio.
- ASIO and Windows audio limitations.
- USB class-compliant hardware.
- Mobile audio session behaviour.

Distinguish clearly between:

1. Implemented and tested.
2. Implemented but awaiting physical hardware testing.
3. Browser-dependent.
4. Operating-system-dependent.
5. Technically unavailable in the current architecture.
6. Requiring native application development.

Never simulate unsupported functionality or present unavailable capabilities as operational.

## 9. Future architecture assessment

Prepare a separate feasibility assessment for:

- Native macOS application.
- Native Windows application.
- Native iOS and iPadOS application.
- Android application.
- AUv3.
- Audio Units.
- VST3.
- Ableton Link.
- Professional multichannel recording.
- Integrated audiovisual performance capture and sharing.

Assess engineering effort, maintainability, potential code reuse, licensing implications and commercial value.

Do not commence native development under this commission.

## 10. Development sequencing

Divide this work into independently testable releases.

| Release | Priority |
|---|---|
| A | Architecture audit and compatibility investigation |
| B | Professional audio input and Apollo Input 4 |
| C | Monitoring, routing and recording integrity |
| D | MIDI device management |
| E | MIDI Learn and persistent mappings |
| F | Advanced MIDI synchronisation and external hardware |
| G | Commercial release compatibility assessment |

Prioritise Releases A–C immediately.

Avoid allowing advanced MIDI or future native application ambitions to delay a usable audio integration release.

## 11. Quality assurance

Establish automated and manual regression testing covering:

- Existing musical functionality.
- Audio stability.
- Device selection.
- Discrete channel identity.
- Recording fidelity.
- Latency.
- Channel switching.
- Permission denial.
- Device disconnection.
- Sleep and wake.
- Mobile behaviour.
- Performance on older hardware.
- Preservation of existing projects and saved settings.

A successful build or passing automated test suite does not establish physical hardware compatibility.

Prepare a plain-English physical testing checklist for Justin.

## 12. Working procedure

Begin with the architecture audit and implementation plan.

Return:

1. Existing capabilities.
2. Confirmed defects.
3. Technical limitations.
4. Recommended architecture.
5. Proposed release sequence.
6. Risks.
7. Immediate Apollo Input 4 solution.
8. Physical testing requirements.
9. Commercial release implications.
10. Recommendations requiring Justin's approval.

Use the existing development and review procedures.

Work on an isolated development branch. Preserve a recoverable baseline. Do not merge or deploy production changes without my approval.

At the end of each substantial release, prepare an independent review brief for ChatGPT through our established relay system.

**The objective is a world-class, expressive, approachable musical instrument that works equally beautifully for someone discovering music on their phone and a professional musician working in a fully equipped studio.**

---

My recommendation is to give Claude this entire brief now. It establishes the long-term architecture while concentrating immediate development on getting your **C414 and Apollo Input 4 recording beautifully through Daybreak**.