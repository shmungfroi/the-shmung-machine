<!-- ChatGPT reply, "shmung reviews" project, 6 Dec 2026. Copied from the ChatGPT page by Claude, with tables kept as Markdown. Wording unchanged; only the layout of the "Top five" and verdict cards was flattened into plain lines. Justin typed nothing: Claude sent "next review" and then the paste version, because ChatGPT couldn't open the review folder on the reviews-setup branch. -->

# **Shmung Machine — Independent review 1**

**Item:** Whole-machine review of function and efficacy | **Version:** EXP 0.3.33 Looks | **Access:** Live app page content and GitHub source code accessible; supplied review brief and framework summary; no screenshots.

**Review date:** 6 December 2026

**Repository evidence:** index.html — main branch. GitHub returned 10,638 lines of source, approximately 1.35 MB, with file identifier `a626949e909131e363afcb1ce4eba48b864fc8d9`.

This review distinguishes between the existence of a feature and its effectiveness as a musical instrument. An implemented feature can receive a PASS for its existence without receiving a PASS for its performance.

I cannot physically play the pads, hear the audio, connect a MIDI controller, measure latency or operate the app on an iPhone. Those matters remain QUERY. No files have been modified.

## **1. Feel and latency**

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F1.1 | Low-latency audio architecture | PASS | REPO — index.html, lines 5980–6053 | The app requests an interactive audio context and uses an AudioWorklet for Daybreak input capture. These are appropriate technical foundations, but do not establish actual pad latency. |
| F1.2 | Hardware-like pad response | QUERY | DESCRIPTION | Zero perceptible latency is central to the vision. Measure the interval between striking a pad and hearing sound on representative devices. |
| F1.3 | Touch and simultaneous pad playing | QUERY | REPO — index.html, lines 4530–4546 | The interface advertises four-touch operation and includes a pad latency diagnostic. Test simultaneous strikes, rapid alternation and repeated hits. |
| F1.4 | MIDI note input | PASS | REPO — index.html, lines 9215–9243 | MIDI access and note-on/note-off handling exist. This establishes an implementation, not controller compatibility or responsiveness. |
| F1.5 | Double triggering and missed hits | QUERY | DESCRIPTION | Test single strikes, rapid rolls, flams and simultaneous mouse, keyboard and touch input. |
| F1.6 | Velocity and choke groups | QUERY | REPO — index.html, sequencer velocity controls | Three sequencer velocity levels are present. The musical behaviour of live velocity and choke groups requires further verification. |
| F1.7 | Audio start on mobile | QUERY | REPO — index.html, lines 64–65 | The source history documents an attempted fix for previous iPhone audio failure. The fix must be verified on an actual iPhone, not assumed successful. |

**Area assessment:** The machine has credible low-latency foundations. Its defining claim — that it feels like an MPC — remains unverified. A timing diagnostic inside the app is useful, but cannot replace measuring the delay through to audible output.

## **2. Musicality**

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F2.1 | Malleable auto-quantise | **FAIL** | REPO — index.html, complete-file terminology search; sequencer controls, line 4923 | No explicit quantise control was found. Live recording is described as writing hits to sequencer steps. This is not equivalent to adjustable timing correction. The machine should allow musicians to retain human timing or progressively tighten it. |
| F2.2 | Swing | PASS | REPO — index.html, line 5686 | Swing is represented in the sequencer state. Preserve this as a separate musical control from quantise strength. |
| F2.3 | Sequencer timing architecture | PASS | REPO — index.html, lines 9549–9586 | Events are scheduled ahead using the audio clock rather than relying exclusively on screen refresh timing. This is a suitable foundation for rhythmic stability. |
| F2.4 | Timing under heavy processing | QUERY | REPO — index.html, lines 9576–9580 | The scheduler advances past overdue steps when sufficiently delayed. This could produce missing hits under heavy processor load. Test while sampling, manipulating Daybreak and running multiple instruments. |
| F2.5 | Slice-edge click prevention | PASS | REPO — index.html, lines 6577–6604 | Zero-crossing snapping is implemented. This is musically valuable and should be retained. It reduces the risk of clicks without guaranteeing click-free playback. |
| F2.6 | Sound quality | QUERY | DESCRIPTION | Listen for clipping, unwanted distortion, slice clicks and harsh artefacts when pitching samples across several octaves. |
| F2.7 | Drum kit variety | PASS | REPO — index.html, lines 4532–4542 | Locally generated 707-, 808- and 909-inspired kits provide three recognisable electronic drum traditions without requiring external sample downloads. |
| F2.8 | Preset musical quality | QUERY | DESCRIPTION | Audition every kit, synth patch and Daybreak preset. Determine whether each offers a distinct musical purpose rather than merely demonstrating a different sound. |
| F2.9 | Tempo range | QUERY | DESCRIPTION | Confirm minimum and maximum tempos, responsiveness to changes during playback, and consistency between the sequencer and tempo-synchronised effects. |

**Area assessment:** Quantisation is the most significant apparent musical omission. Swing, step recording and quantisation are three different capabilities.

A musician should be able to choose between an uncorrected performance, a gently corrected groove and strict rhythmic alignment. The ability to create an imperfect but compelling groove matters particularly when teaching popular and electronic music.

## **3. MPC-likeness**

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F3.1 | Sixteen-pad layout | PASS | REPO — index.html, lines 4524–4546 | The basic sixteen-pad arrangement and full-screen performance mode establish an appropriate MPC-style foundation. |
| F3.2 | Multiple pad banks | QUERY | REPO — index.html, lines 4532–4543, 6603 | The inspected interface establishes one sixteen-pad bank. No additional playable banks were established. Confirm whether students can access more sounds without replacing existing pads. |
| F3.3 | Full Level | PASS | REPO — index.html, line 4530 | Full Level is explicitly identified in the pad interface. This finding confirms its presentation only; switching between full-level and dynamic playing remains unverified. |
| F3.4 | Note Repeat | QUERY | REPO — index.html, complete-file terminology search | No explicitly named Note Repeat function was located. Confirm whether holding a pad can generate tempo-synchronised repeated hits. |
| F3.5 | Sixteen Levels | QUERY | REPO — index.html, complete-file terminology search | No explicitly named equivalent was located. Confirm whether one sound can be distributed across the pads at different velocities or pitches. |
| F3.6 | Choke groups | PASS | REPO — index.html, lines 4592–4593, 7120 | Four choke groups are available. Triggering a pad stops other pads belonging to its group. This supports open/closed hi-hat and sample-cutting techniques. |
| F3.7 | Independent sampling engine | PASS | REPO — index.html, lines 4740–4765 | The chromatic sampler has independent source material, editing and transfer controls. Its independence from the drum pads is musically useful. |
| F3.8 | Sample-to-pad workflow | PASS | REPO — index.html, lines 4750–4761 | Loading, capturing, transferring and slicing samples to pads are explicitly provided. |
| F3.9 | Step and live recording | PASS | REPO — index.html, line 4923 | Both methods are documented in the sequencer interface. Their effectiveness still requires performance testing. |
| F3.10 | Pattern and song arrangement | QUERY | REPO — index.html, line 5686 | Multi-bar sequence state exists. A complete pattern-chaining and song-arrangement workflow has not been established. |
| F3.11 | Built-in synthesiser | PASS | REPO — index.html, lines 9213, 9240–9251 | The source establishes a synth with oscillator, filter and pitch-bend controls. This supports the MPC 5000-inspired concept. |
| F3.12 | MIDI velocity | PASS | REPO — index.html, lines 9228–9241 | Incoming MIDI velocity is passed to the pads, sampler and synth. Its audible response remains untested. |
| F3.13 | MIDI pad mapping | **FAIL** | REPO — index.html, lines 9232–9235 | Incoming note numbers are mapped to pads through a fixed repeating sixteen-note arrangement beginning at MIDI note 36. Controllers with different assignments cannot be assumed to match the intended layout. The inspected handler provides no user mapping or MIDI learn. |
| F3.14 | MIDI device selection | **FAIL** | REPO — index.html, line 9215 | The first available MIDI input is selected automatically. A student with multiple connected devices needs an explicit way to choose the controller. |
| F3.15 | MIDI clock | **FAIL** | REPO — index.html, lines 9228–9252 | The inspected MIDI message handler processes notes, pitch bend and one filter controller message, but does not process incoming MIDI clock or transport messages. External synchronisation is not established. |
| F3.16 | Hardware-equivalent performance | QUERY | DESCRIPTION | Test with an actual sixteen-pad controller, including hot-plugging, velocity, sustained notes, rapid rolls and switching instrument targets. |

**Area assessment:** The Shmung Machine already has substantial functional overlap with an MPC. Its strongest foundations are sampling, slicing, choke groups, sequencing and independent synthesis.

The largest apparent gaps from a hardware musician's perspective are:

- Adjustable quantisation.
- Configurable MIDI integration.
- Note Repeat.
- Multiple pad banks.
- Pattern chaining and arrangement.

The last three require confirmation before being treated as development requirements.

## **4. Daybreak and the shared live input**

Daybreak deserves particular attention because it is the original educational purpose of the machine, rather than an additional groovebox feature.

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F4.1 | Independent delay parameters | PASS | REPO — index.html, lines 5115–5138 | Echo timing, feedback and echo level have individual controls. Tempo-synchronised and free-time delay modes are available. |
| F4.2 | Modulation depth | PASS | REPO — index.html, lines 7928–7940 | The saved Daybreak parameters include filter type, rate, depth, resonance, direction, position and transformation mix. These provide substantial scope for sound manipulation. |
| F4.3 | Independent control of musical parameters | QUERY | DESCRIPTION | The teacher reports difficulty controlling individual parameters. Test with Character fixed, adjusting each parameter separately to establish its audible effect and interaction with other controls. |
| F4.4 | Character macro | QUERY | REPO — index.html, line 5290 | Character is described as moving from clean echo to controlled chaos. Establish precisely which parameters it changes and whether those changes override or interact with manual adjustments. |
| F4.5 | Performance functions | PASS | REPO — index.html, lines 5128–5138, 5296 | Hold, Clear echoes, feedback indication, a limiter indicator and test sound are appropriate performance-oriented facilities. |
| F4.6 | Input device and channel selection | PASS | REPO — index.html, lines 5099–5111, 8664–8667 | The app provides input selection, channel selection, input gain and input/return metering. |
| F4.7 | Raw musical input | PASS | REPO — index.html, line 8666 | The microphone request disables automatic gain control, noise suppression and echo cancellation. This is appropriate for musical input, where speech-processing algorithms can alter the intended sound. Actual browser compliance remains untested. |
| F4.8 | Feedback management | PASS | REPO — index.html, lines 5295, 5532, 8660–8667 | Monitoring controls, headphone advice and loopback-input blocking are present. This does not eliminate acoustic feedback risk. |
| F4.9 | Input permission and switching | QUERY | REPO — index.html, lines 8660–8667 | Connection and disconnection handling exists. Test permission refusal, permission recovery, unplugging an interface and changing inputs while the machine is running. |
| F4.10 | Shared input behaviour | QUERY | DESCRIPTION | Establish whether Daybreak, Effects, pad sampling and chromatic sampling can use the same input without unexpected interruptions, duplicated monitoring or changes in gain. |
| F4.11 | Monitoring latency | QUERY | DESCRIPTION | Measure live-input round-trip latency independently of the pad latency measurement. |
| F4.12 | Assessment suitability | QUERY | DESCRIPTION | A student should be able to demonstrate rhythmic delay, feedback, filtering, modulation and texture independently. A controlled listening and performance trial is needed. |

**Area assessment:** Daybreak appears technically extensive enough to support meaningful sound-design education. Whether it is sufficiently controllable is a different question.

The priority is not necessarily adding more effects. It is ensuring that students can understand and deliberately reproduce a musical transformation.

For example:

| Musical intention | Parameter students should be able to isolate |
| --- | --- |
| Create rhythmic displacement | Delay time |
| Extend a sound into silence | Feedback |
| Change the prominence of echoes | Echo level |
| Darken successive repeats | Low-pass filtering |
| Create periodic timbral movement | Modulation rate and depth |
| Create a sustained sound texture | Hold |
| Transform a recognisable source | Character |

The Character control should complement this understanding rather than obscure the relationship between individual controls and their audible consequences.

## **5. Workflow and discoverability**

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F5.1 | Kit loading | PASS | REPO — index.html, lines 4532–4543 | The kit selector and Load kit to all pads button communicate a straightforward task. |
| F5.2 | Sampler navigation | **FAIL** | REPO — index.html, lines 4462–4470, 4740–4765 | The sampler is located under Sampling keyboard, despite being a substantial independent engine. A student looking specifically for a sampler must infer this relationship. Naming it Sampler / Keys would make its purpose clearer. |
| F5.3 | Sample editing and slicing | PASS | REPO — index.html, lines 4599–4696, 4750–4765 | Waveform editing, slicing and pad transfers are represented explicitly rather than hidden entirely behind settings. |
| F5.4 | Beginner Guide | PASS | REPO — index.html, lines 5273–5284 | The Guide provides a concise five-stage introduction: wake the sound, load, play, sequence and save. This is a sound instructional sequence. |
| F5.5 | Guide discoverability | PASS | REPO — index.html, line 4470 | Guide has a dedicated main navigation tab. |
| F5.6 | Guide search | QUERY | REPO — index.html, line 5271 | A no-results message is present, suggesting search functionality. Test searches for common student terms, including sample, chop, save, silence and microphone. |
| F5.7 | Terminology | QUERY | REPO — index.html, lines 4740–4765 | Terms such as chromatic sampler program and pad transfer target are accurate but may be unfamiliar to beginners. Establish whether students can complete tasks without understanding the technical vocabulary first. |
| F5.8 | Default Daybreak view | QUERY | REPO — index.html, lines 4462–4463, 5283 | Daybreak is prioritised, with a separate Full Machine mode. This suits the original performance unit but may complicate first entry for students wanting to make beats. |
| F5.9 | Destructive kit loading | QUERY | REPO — index.html, lines 4532–4542 | The interface explicitly warns that loading a kit replaces all sixteen pads. Confirm that replacement requires appropriate confirmation and that previous samples can be recovered. |
| F5.10 | Independent student workflow | QUERY | DESCRIPTION | No interactive walkthrough or student observation was possible. Actual steps, delays and mistakes cannot be reported. |

### **Estimated workflow from the source**

This is a reading of the interface and Guide, not an observed user test.

| Task | Apparent minimum actions | Potential stumbling point |
| --- | --- | --- |
| Load the default kit | 2–3 | Finding Full Machine if Daybreak Focus is active |
| Play a sound | 1 | Initial browser audio activation |
| Create a simple beat | 3 or more | Understanding sequencer rows and velocity cycling |
| Load and slice a sample | 4 or more | Finding the sampler, choosing a slice count and managing destination pads |
| Capture original audio | 4 or more | Microphone permission, input selection and recording controls |
| Save transferable work | 2 or more | Distinguishing browser saves from downloadable project files |

The apparent minimum is reasonable. The unresolved question is how many additional decisions a novice encounters along the way.

For the classroom, the appropriate test is to give students an outcome rather than instructions: create a beat, introduce an original sample, make a variation and submit the result. Observe where they stop or request assistance.

## **6. Design and beauty**

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F6.1 | Distinctive visual identity | PASS | REPO — index.html, lines 3608–3624 | Garden includes individually designed SVG motifs for modules and pads. This establishes a bespoke visual language beyond conventional software controls. |
| F6.2 | Consistency across Looks | QUERY | REPO — index.html, line 3883 onwards | The current release extends the crown treatment across Looks. Rendered comparisons are necessary to judge consistency. |
| F6.3 | Generic gradients | QUERY | REPO — index.html, lines 688–698, 1642–1646 | Gradients appear in backgrounds, effect cards and rotary controls. These are potential sources of generic visual styling, although gradients alone are not evidence of poor design or AI authorship. |
| F6.4 | Generic card layouts | QUERY | REPO — index.html, lines 4744–4765 | The sampler uses a card-based structure. A rendered view is required to determine whether this supports the workflow or unnecessarily fragments it. |
| F6.5 | Filler language | PASS | REPO — index.html, lines 5273–5296 | The inspected Guide passages are practical, instructional and largely free from promotional filler. |
| F6.6 | Legibility | QUERY | DESCRIPTION | Inspect all Looks at normal laptop resolution, on a classroom projector and on mobile. Small parameter labels warrant particular attention. |
| F6.7 | Mobile visual identity | QUERY | REPO — index.html, line 5495 | The Guide states that phones always use Garden. Confirm whether restricting Looks on phones remains necessary and desirable. |
| F6.8 | Overall beauty | QUERY | DESCRIPTION | No screenshots or rendered interactive views were available. An aesthetic verdict would be speculative. |

**Area assessment:** There is evidence of deliberate visual authorship in the Garden motifs. The source suggests an instrument attempting to establish its own identity rather than simply imitate existing music software.

The appropriate aesthetic principle is that decorative identity should strengthen, rather than compete with, musical functionality. A musician should be able to recognise a control through its position, shape and purpose without repeatedly reading its label.

I cannot responsibly identify particular sections as looking AI-generated without seeing their rendered appearance.

## **7. Reliability**

This is the most consequential area for classroom deployment. A student can tolerate an unattractive control more readily than the loss of an assessment submission.

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F7.1 | Named project saves | PASS | REPO — index.html, lines 9869–9898 | Named saves, opening and deletion are implemented using the browser's database. |
| F7.2 | Rolling autosave | PASS | REPO — index.html, lines 9869–9878, 9900 | Five rolling recovery saves and a thirty-second autosave timer are implemented. |
| F7.3 | Autosave during playback | **FAIL** | REPO — index.html, lines 9876–9878 | Autosave returns without saving whenever transport is running or master recording is active. A student composing while a pattern loops may accumulate an extended period of unsaved work. |
| F7.4 | Autosave failure notification | **FAIL** | REPO — index.html, line 9878 | Autosave errors are written to the browser's developer console, rather than explicitly communicated to the student. A failed recovery save must be visible to the musician. |
| F7.5 | Recovery after interruption | QUERY | REPO — index.html, lines 9900–9904 | Saving is attempted when the page becomes hidden and after stopping playback. Test sudden closure, battery exhaustion, browser crashes and mobile app switching. These events may prevent the save from completing. |
| F7.6 | Project content preservation | PASS | REPO — index.html, lines 7882–7940 | Project serialisation includes pad audio, sample edits, independent sampler audio, synth settings, sequences, effects, mixer settings and Daybreak parameters. |
| F7.7 | Portable project export | PASS | REPO — index.html, lines 8084–8089, 9305 | Complete projects can be downloaded as `.ovslab` files and loaded again. This confirms that project portability exists in the implementation. |
| F7.8 | Cross-device project restoration | QUERY | REPO — index.html, lines 7966–8081 | The project-loading implementation exists. A full round-trip test is required to establish that audio, settings, sequences and routing survive transfer between different devices. |
| F7.9 | Browser storage deletion | **FAIL** | REPO — index.html, lines 5523, 8092–8119 | Browser-local projects are vulnerable to browser data deletion. The Guide correctly warns about this, but students who rely exclusively on autosave can lose their work. |
| F7.10 | WAV export | PASS | REPO — index.html, lines 5520–5521 | Pattern export and live performance recording are documented as distinct functions. |
| F7.11 | WAV export fidelity | QUERY | DESCRIPTION | Compare exported audio with live playback, including effects, swing, sample tails, synth release and the optional metronome. |
| F7.12 | PWA registration | PASS | REPO — index.html, lines 10021–10022 | Service-worker registration is implemented. Installation behaviour has not been tested. |
| F7.13 | Offline operation | **FAIL** | REPO — sw.js, complete file | The service worker deliberately deletes caches and does not maintain an offline application copy. An installed app cannot be relied upon to launch without internet access. |
| F7.14 | Project version identification | **FAIL** | REPO — index.html, lines 7894–7896 | Exported projects still identify their originating app as EXP 0.3.13.1. This is inconsistent with EXP 0.3.33 and complicates troubleshooting. It does not itself establish a file-format incompatibility. |
| F7.15 | Public version identification | **FAIL** | REPO — index.html, lines 252, 2441 | The page description advertises EXP 0.3.13.1 while the page title identifies EXP 0.3.33. Release identification should be consistent. |
| F7.16 | Browser and device compatibility | QUERY | DESCRIPTION | No physical cross-platform compatibility testing was performed. |

### **Device verification requirements**

| Platform | Result | Essential tests |
| --- | --- | --- |
| Chrome desktop | QUERY | Full workflow, MIDI, audio export |
| Edge desktop | QUERY | MIDI, school-managed permissions |
| Firefox | QUERY | Audio, MIDI, recording and export |
| Safari macOS | QUERY | Audio activation, input and recording |
| iPhone 15 Pro Max | QUERY | Previous audio failure, silent mode, touch, microphone |
| iPad | QUERY | Multitouch pads, layout, fullscreen mode |
| Android | QUERY | Audio latency, touch, recording and installation |
| Chromebook | QUERY | Processor load, browser restrictions, storage |
| Low-powered Windows laptop | QUERY | Timing stability, project saves, simultaneous effects |
| Installed PWA | QUERY | Launch, updates, recording and storage |

**Area assessment:** The project-saving system is more substantial than the initial brief suggested. Portable project export is already present; it does not need to be invented.

The key weakness is the difference between having an autosave system and guaranteeing effective recovery. The existing system deliberately suspends autosaving during two activities that are central to the instrument: playback and recording.

No actual loss of student work was observed during this review. The FAIL findings identify source-confirmed conditions under which protection is inadequate.

## **8. Accessibility**

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F8.1 | Keyboard focus styling | PASS | REPO — index.html, lines 839–840, 1396 | Explicit focus styles exist for buttons, inputs, selectors, pads, keys and expandable controls. |
| F8.2 | Accessible control names | PASS | REPO — index.html, lines 4462, 4543–4546, 4764 | Navigation, pad groups, diagnostics and waveform editing include accessibility labels. This is positive implementation evidence, not proof of complete coverage. |
| F8.3 | Keyboard musical performance | PASS | REPO — index.html, lines 5505–5506, 9207–9211 | Computer-keyboard playing for sampler and synth, and space-bar transport control, are implemented or explicitly documented. |
| F8.4 | Keyboard-only operation | QUERY | DESCRIPTION | Completing sampling, slicing, sequencing, mixing and exporting without a mouse has not been tested. Musical keyboard shortcuts do not establish keyboard accessibility. |
| F8.5 | Graphical editing accessibility | QUERY | REPO — index.html, lines 6877–6879 | Some waveform editing supports arrow-key interaction. Confirm whether every graphical editing operation has an equivalent keyboard control. |
| F8.6 | Screen-reader operation | QUERY | DESCRIPTION | Test with VoiceOver and NVDA, particularly dynamic pad names, sequencer steps, sliders and changing status messages. |
| F8.7 | Contrast across Looks | QUERY | DESCRIPTION | Measure text and control contrast across every Look, including active, inactive, disabled and focused states. |
| F8.8 | Colour-dependent meaning | QUERY | REPO — index.html, lines 788–796, 3370–3378 | Sequencer velocity uses colour and brightness differences. Confirm whether individual steps also communicate velocity through text, shape or an accessible value. |
| F8.9 | Reduced-motion support | PASS | REPO — index.html, line 3593 | At least part of the Garden animation respects the device's reduced-motion preference. Coverage across the complete application remains unverified. |
| F8.10 | Text size and touch targets | QUERY | REPO — index.html, line 2433 | Some sampler controls use text sized at 0.63 rem, which warrants inspection. Test readability, browser zoom and ease of touch operation. |

**Area assessment:** Accessibility has received explicit implementation attention. It would be incorrect to characterise the app as accessibility-blind.

Nevertheless, accessible labels and focus styling are starting points. The relevant test is whether a musician with a disability can independently complete the same musical tasks as other students.

## **9. Classroom use**

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F9.1 | Submission of editable compositions | PASS | REPO — index.html, lines 8084–8089, 9305 | Portable project files provide a mechanism for students to submit editable work to their teacher. |
| F9.2 | Submission of audible work | PASS | REPO — index.html, lines 5520–5521 | Pattern WAV export and performance recording provide separate mechanisms for composition and performance evidence. |
| F9.3 | Assessment reproducibility | QUERY | DESCRIPTION | Confirm that the teacher can open submitted projects on another computer and hear the same musical result. |
| F9.4 | Evidence of musical understanding | QUERY | DESCRIPTION | Determine whether students can explain and demonstrate their use of timing, texture, timbre, dynamics, layering and manipulation rather than merely select presets. |
| F9.5 | Shared-device storage | **FAIL** | REPO — index.html, lines 9863–9898 | Saved projects are held in a common database for the browser profile. The save index has no student separation mechanism. Students using the same browser profile could access or overwrite each other's named work. |
| F9.6 | Project naming privacy | QUERY | REPO — index.html, line 9895 | Named saves use unrestricted text. Classroom instructions should require student codes rather than names, especially on shared devices. |
| F9.7 | Audio privacy | PASS | REPO — index.html, lines 7217–7230, 7882–7905 | The inspected recording and saving paths process audio locally and include it in local project files. No remote recording upload is established by these paths. |
| F9.8 | Tracking and remote data transfer | QUERY | REPO — index.html, source inspection | No obvious application-level analytics or upload mechanism was identified in the inspected source. A browser network audit is necessary before claiming that no user information is transmitted. Hosting services may also maintain ordinary access logs. |
| F9.9 | Locked-down school devices | QUERY | DESCRIPTION | Test microphone permissions, Web MIDI, local downloads, IndexedDB storage and installation under actual school-managed browser policies. |
| F9.10 | First-lesson readiness | QUERY | DESCRIPTION | Establish whether a class can begin making music within five minutes without individual technical intervention. |
| F9.11 | Classroom recovery | QUERY | REPO — index.html, lines 5523–5536 | The Guide includes recovery instructions. Test whether students can recognise a failed save and recover their work independently. |

### **Educational efficacy**

The machine potentially supports three distinct forms of music-making:

**Performance**

Live-input manipulation, expressive pad playing, keyboard performance and real-time effects.

**Composition**

Sampling, rhythmic organisation, melodic sequencing, layering and structural development.

**Production**

Sound design, editing, synthesis, mixing, processing and exporting a finished recording.

These are meaningful musical practices rather than isolated software exercises.

The educational opportunity is to enable students to move freely between the three. A sound captured during performance becomes compositional material; that material is edited, arranged, performed again and eventually mixed into a finished recording.

The application already contains many of the mechanisms needed for this cycle. The unresolved issue is how effectively students can move between them without teacher intervention.

## **10. Long-term viability**

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F10.1 | Single-file distribution | PASS | REPO — index.html | The application is largely contained in one HTML file. This keeps distribution simple and avoids a complicated installation process. |
| F10.2 | Maintainability | **FAIL** | REPO — index.html, 10,638 lines, 1.35 MB | Numerous generations of styles, audio functions, interface logic and release corrections coexist in the same large file. This increases the risk of unrelated features breaking during development. |
| F10.3 | Regression history | QUERY | REPO — index.html, lines 64–65, 9548 | The source documents previous iPhone audio and sequencer regressions. Confirm what automated checks currently prevent these failures from recurring. |
| F10.4 | GitHub Pages deployment | PASS | DESCRIPTION | The authoritative student link is associated with the repository. This is an appropriate distribution model for a free browser instrument. |
| F10.5 | Duplicate deployment | **FAIL** | DESCRIPTION | Netlify is described as serving an obsolete manual deployment. Maintaining two public versions creates confusion about available features, fixes and project compatibility. |
| F10.6 | Cross-origin isolation and latency | QUERY | REPO — index.html, complete-file search | No explicit `SharedArrayBuffer` or `crossOriginIsolated` usage was found. Cross-origin isolation alone does not demonstrate a latency improvement for the existing audio engine. |
| F10.7 | Hosting cost | QUERY | DESCRIPTION | The static, locally processed architecture should limit ongoing infrastructure costs. Actual hosting limits, traffic and future expenditure have not been verified. |
| F10.8 | Browser-feature dependency | QUERY | REPO — index.html, lines 6053, 7217–7230, 8092–8098, 8664–8667, 9215 | The machine depends on several browser capabilities, including Web Audio, MediaRecorder, IndexedDB, microphone access and Web MIDI. Their combined reliability requires an explicit compatibility matrix. |
| F10.9 | App Store viability | QUERY | DESCRIPTION | A packaged application is conceivable, but no native application, distribution process, compatibility assessment or current App Store compliance review was established. |
| F10.10 | Release integrity | **FAIL** | REPO — index.html, lines 252, 2441, 7896 | Several version identifiers disagree. A single authoritative release identifier would improve technical support and project compatibility tracking. |

### **GitHub Pages versus Netlify**

My recommendation is to retain GitHub Pages as the authoritative student link for now.

| Consideration | GitHub Pages | Netlify |
| --- | --- | --- |
| Current release | EXP 0.3.33 | EXP 0.3.13.1, per brief |
| Repository integration | Current authoritative deployment | Manual deployment, per brief |
| Static browser app suitability | Suitable | Suitable |
| Custom response headers | Limited | Greater configuration flexibility |
| Demonstrated audio latency advantage | Not established | Not established |
| Recommended present role | Student-facing release | Potential controlled test deployment |

There is no established technical reason in the inspected source to migrate the students to Netlify.

Cross-origin isolation could become relevant if a future audio architecture makes deliberate use of shared memory between processing threads. It should not be treated as a performance upgrade without comparative measurements.

### **Single-file architecture**

The single-file principle should be distinguished from the single-file development process.

A browser instrument can be distributed as one HTML file while being developed as logically separated components. This distinction would preserve the simplicity of the student-facing product while reducing development risk.

The existing file size alone does not justify a rewrite. The concern is the accumulation of responsibilities and historical corrections within the same source file.

### **App Store release**

A future application could potentially use a packaged web application or a native audio implementation. Neither approach guarantees lower latency merely by existing outside the browser.

An App Store investigation would need to consider native audio and MIDI access, application lifecycle, audio interruptions, file management, offline operation, accessibility, privacy disclosures, distribution requirements and ongoing maintenance.

I would place this below improving the existing universal browser release. Students benefit more immediately from reliable access on devices they already possess.

# **Supplementary source findings**

The final source inspection clarified several matters that were initially marked QUERY. These are additional findings rather than replacements for unperformed tests.

| ID | Finding | Result | Based on | Detail and suggested direction |
| --- | --- | --- | --- | --- |
| F2.10 | Tempo range | PASS | REPO — index.html, lines 4386, 5075 | Tempo controls support 40–220 BPM. This is a reasonable range for most classroom music-making. |
| F2.11 | Swing subdivisions | PASS | REPO — index.html, lines 4906–4907 | Swing offers both eighth-note and sixteenth-note subdivisions. |
| F4.13 | Shared dry-input capture | PASS | REPO — index.html, lines 7217–7230 | Pad recording draws from the shared dry-input stream rather than recording the processed Daybreak output. This preserves reusable original material. |
| F5.11 | Guide search implementation | PASS | REPO — index.html, lines 5264–5271, 10405 | An explicit searchable Guide interface and associated JavaScript were located. F5.6 remains QUERY for actual search usability. |
| F7.17 | Dirty-state tracking coverage | QUERY | REPO — index.html, lines 5833, 9861 | Project changes are marked through the edit-history commit mechanism. Confirm that every musically significant edit enters that mechanism, including live-recorded notes and changes to routing. |
| F8.11 | Search field readability | PASS | REPO — index.html, lines 3739–3741 | The Guide search field has a 46-pixel minimum height, 16-pixel text and explicit focus styling. |

# **Top five things to fix**

In order of likely impact on students. This ordering is my independent judgement, not an approved development roadmap. Where a concern remains QUERY, validation should precede changes.

**01 · Protect students' work** — F7.3 · F7.4 · F7.9 · F9.5. Address autosave suspension, communicate failed saves clearly and make portable project saving an obvious part of the workflow. Establish safe project handling on shared devices. Losing a student's composition or assessment is the highest-impact failure.

**02 · Establish reliable instrument response across devices** — F1.2 · F1.5 · F1.7 · F2.4 · F7.16. Measure and test latency, missed hits, rapid playing, audio activation and timing stability on real school devices and the iPhone 15 Pro Max. Fix demonstrated failures before expanding the feature set.

**03 · Introduce genuinely malleable quantisation** — F2.1. Allow students to preserve, gently tighten or strictly correct the timing of recorded performances. This is central to the stated MPC vision and to teaching expressive rhythmic performance.

**04 · Make Daybreak musically controllable** — F4.3 · F4.4 · F4.12. Verify the independent audible effect of every parameter and clarify its relationship with Character. The original educational purpose of the machine must remain a priority as the broader groovebox develops.

**05 · Simplify the journey from first sound to finished work** — F5.2 · F5.8 · F5.10 · F9.10. Improve sampler discoverability and establish a coherent path through loading, capturing, chopping, sequencing and exporting. Test this with students completing a musical task without teacher assistance.

Configurable MIDI mapping and device selection are the next priorities specifically for achieving the hardware-controller vision.

# **Overall independent verdict**

## **Substantial musical foundation; full efficacy not yet verified**

- Functional scope: Substantial
- Hardware equivalence: Unverified
- Classroom reliability: Needs attention

The Shmung Machine contains the foundations of a credible musical instrument. Its development priorities should now favour reliability, responsiveness, expressive control and the coherence of the musical workflow over simply accumulating additional features.

The source establishes that this is considerably more than a basic browser drum machine. Independent sampling, synthesis, shared live input, modulation, routing, sequencing, project portability and performance recording give it considerable musical scope.

The question is no longer simply whether the machine has enough features. It is whether those features behave together as an instrument.

An MPC is compelling not because of the number of functions in its menus, but because a musician can develop an immediate physical and musical relationship with it. The Shmung Machine should be judged against that standard.

## **Review limitations and scope declaration**

- GitHub source access was successful using the repository connection. The source was inspected through targeted sections and full-file searches, rather than a line-by-line exhaustive audit.
- The live application's published page content was accessible, but interactive operation was not performed. Consequently, no finding is classified as LIVE APP.
- No screenshots, audible output, physical MIDI controllers or real-device performance measurements were available.
- The supplied framework summary was accepted as the review scope, and the absence of earlier registers was accepted as stated.
- PASS findings concerning implementation do not constitute release certification or confirmation of runtime reliability.
- The hosting and App Store discussion is an architectural assessment, not a verified audit of current provider pricing or distribution policies.
- No code, framework, repository files or deployment settings have been modified.

**Recommended disposition:** Record the findings for Claude's consideration. Resolve the source-confirmed reliability issues and obtain practical evidence for the key musical QUERY findings before declaring the MPC-equivalence objective achieved.

Save as: reviews/spec-machine-review/REVIEW-1-chatgpt.md
