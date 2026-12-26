# Browser music lab

A collection of small, hands-on experiments for exploring sound and music in the browser: synthesis, harmony, rhythm, the math behind them, and some cymatics. Built with Claude (and ChatGPT for getting started).

Most of the projects are a single HTML file with no build step, no install and no dependencies. Download the file, open it in a browser, and play.

> Enjoy this Golden Age while it lasts!

---

## Quick start

**Play online, with nothing to download: [ascardoso.github.io/browser](https://ascardoso.github.io/browser/)**

1. Open any `.html` link below from that page in a modern browser (Chrome, Edge, Firefox or Safari).
2. Click or press a key once on the page. Browsers only allow sound after you interact with a page.
3. Start at a low volume. Some experiments produce pure tones or loud resonances.

The two projects under [Tools](#tools) don't run online; they need to be started on your own computer.

To keep your own copy, clone or download the repo and open the `.html` files from there:
```sh
git clone https://github.com/ascardoso/browser.git
```

**MIDI:** pages with MIDI in or out need a browser that supports Web MIDI, such as **Chrome** or **Edge** on a computer. Safari and phone browsers don't support it, but the on-screen keys still work.

**Microphone:** pages that listen to the microphone need a secure context. The online version is one. With your own copy, serve the folder locally instead of opening the file directly:
```sh
python3 -m http.server 8000
# then visit http://localhost:8000
```

---

## The experiments

Each folder has its own README with details.

### Sound generation

Start here. Each project adds something to the ones before it: one wave, two waves, a stack of harmonics, breath and vibrato, filters, waves that bend other waves, waves that change shape, and finally your own voice.

| Project | What it does | Open |
|---|---|---|
| 1. [Tone Generator](FrequencyGenerator/) | A continuous tone from 20 Hz to 20 kHz on a logarithmic slider, with an oscilloscope. | [`ToneGenerator.html`](FrequencyGenerator/ToneGenerator.html) |
| 2. [Lissajous Playground](Lissajous/) | Two oscillators on an XY oscilloscope, with ratio presets and a phase slider, heard and seen at once. | [`lissajous-playground.html`](Lissajous/lissajous-playground.html) |
| 3. [Harmonic Evolution Studio](HarmonicSynthesis/) | An additive synth with 16 harmonics. Draw an amplitude curve for each one and hear how the tone evolves. | [`index.html`](HarmonicSynthesis/index.html) |
| 4. [Spectral Evolution Lab](SpectralEvolution/) | A flute-like tone (harmonics, breath noise and vibrato) shown live as a waveform, spectrum and spectrogram. | [`spectral-evolution-lab-v2.html`](SpectralEvolution/spectral-evolution-lab-v2.html) |
| 5. [Virtual Analog Lab](VirtualAnalogLab/) | A sawtooth and ladder-filter synth voice that lets you hear naive versus anti-aliased oscillators and linear versus saturating filters, with a live spectrum and scope. | [`Virtual Analog Lab.html`](VirtualAnalogLab/Virtual%20Analog%20Lab.html) |
| 6. [FM Lab](FMLab/) | A visual playground for frequency modulation (FM) synthesis. Several versions, from the basic lab to 4 operators with algorithms and presets, a patch library, MIDI input and a DX7-style piano. Includes notes on the math. | [`FM_Lab.html`](FMLab/FM_Lab.html), [`FM_Math.md`](FMLab/FM_Math.md) |
| 7. [Wavetable Flute](WavetableFlute/) | A wavetable synth in the spirit of the Fairlight CMI and PPG Wave, with a 3D waterfall of 32 single-cycle waves. | [`Wavetableflute.html`](WavetableFlute/Wavetableflute.html) |
| 8. [Vocoder](Vocoder/) | The wavetable synth used as a carrier for a vocoder, so your voice makes it "talk". Wavetable and channel vocoder versions. | [`Wavetable_vocoder.html`](Vocoder/Wavetable_vocoder.html), [`Channel_vocoder.html`](Vocoder/Channel_vocoder.html) |

### Music theory

A separate path, also from simplest to most complex: name one chord, see the chords in a key, turn any chord to a new root, put them in order, connect them smoothly, colour them, leave the key, then use it all in jazz. You can start here without doing the sound projects first.

| Project | What it does | Open |
|---|---|---|
| 1. [MIDI Chord Keyboard](VisualKeyboard/) | Names the chord you are playing in real time, from a MIDI keyboard, the on-screen piano or the computer keyboard. A full 88-key version too. | [`MIDI Chord Keyboard.html`](VisualKeyboard/MIDI%20Chord%20Keyboard.html), [`MIDI_Chord_Keyboard_88.html`](VisualKeyboard/MIDI_Chord_Keyboard_88.html) |
| 2. [Circle of Fifths](CircleOfFifths/) | A wheel that plays the chords of every major and minor key, by fifths or fourths. Build triads up to 13ths, compare natural and harmonic minor, and hear why chords resolve. | [`CircleOfFifths.html`](CircleOfFifths/CircleOfFifths.html) |
| 3. [Chord Shapes](ChordShapes/) | Each kind of chord is one fixed shape on the wheel. Turn it to any root, and the piano shows the keys and how your hand gets there. Play paths around the wheel, then test yourself with the keys dark. | [`ChordShapes.html`](ChordShapes/ChordShapes.html) |
| 4. [Chord Lab](ChordLab/) | A chord progression builder: pick a key, tap chords onto a strip, rearrange and hear them. Versions with voicings and MIDI export. | [`Chord Lab.html`](ChordLab/Chord%20Lab.html) |
| 5. [Voice Leading](VoiceLeading/) | Chords as singers' lines. Drag the notes, hear each voice alone, and compare smooth moves with sliding blocks and jumps. Parallel fifths and octaves light up. | [`VoiceLeading.html`](VoiceLeading/VoiceLeading.html) |
| 6. [Altered Chords](AlteredChords/) | Bend a note without leaving the key: borrowed chords, secondary dominants, the Neapolitan and augmented sixths. Swap plain and altered while it plays, and see where each altered note goes. | [`AlteredChords.html`](AlteredChords/AlteredChords.html) |
| 7. [Chromatic Mediants](ChromaticMediants/) | Chords a third apart from different keys, drawn as triangles and squares on the circle of fifths. See which note stays and which move, and hear the colour change. | [`ChromaticMediants.html`](ChromaticMediants/ChromaticMediants.html) |
| 8. [Modulation](Modulation/) | Moving home from one key to another. See the chords two keys share, travel by a shared, borrowed or altered chord, and test whether the new key convinces you. | [`Modulation.html`](Modulation/Modulation.html) |
| 9. [Changes Coach](ChangesCoach/) | A patient piano practice page for jazz chord changes. Type a tune's chords, play them, and get hints only after you've had time to think. | [`Changes coach.html`](ChangesCoach/Changes%20coach.html) |
| 10. [Walking Bass](WalkingBass/) | A rule-based jazz walking bass generator with swing and humanization, plus piano comping and ride cymbal. A live browser page and a Python script that writes MIDI files. | [`Walking bass, live chord comp.html`](WalkingBass/Walking%20bass,%20live%20chord%20comp.html), [`walking_bass.py`](WalkingBass/walking_bass.py) |

### Emergence, visuals and science

| Project | What it does | Open |
|---|---|---|
| [Sonic Experiments](Sonic%20Experiments/) | "Emergent Music": small systems of musical agents with simple rules, where rhythm and harmony arise from interaction rather than composition. | [`harmonic_emergence.html`](Sonic%20Experiments/harmonic_emergence.html), [`rhythmic_communities.html`](Sonic%20Experiments/rhythmic_communities.html), [`the_gathering.html`](Sonic%20Experiments/the_gathering.html), [`living_music_v3.html`](Sonic%20Experiments/living_music_v3.html) |
| [Cymatics](Cymatics/) | Simulations of standing-wave patterns and a 2D fluid surface, which can be driven by the microphone. | [`CymaticsSimulation.html`](Cymatics/CymaticsSimulation.html), [`FluidCymatics.html`](Cymatics/FluidCymatics.html) |
| [Equilibrium](Equilibrium/) | A listening instrument that blends simulated body signals with the world around you, live through the microphone, from a recording or synthesized. A joystick sets the balance between inside and outside. | [`Equilibrium.html`](Equilibrium/Equilibrium.html) |
| [Brainwave Simulator](Brainwave%20Simulator/) | Five sliders stand in for EEG bands and are turned into instruments and notes, with MIDI out. Simulated data, for designing a mapping before real electrodes. | [`Brainwave Sonification Simulator.html`](Brainwave%20Simulator/Brainwave%20Sonification%20Simulator.html) |

### Tools

| Project | What it does | How to run |
|---|---|---|
| [Movie Maker](Movie%20Maker/) | Turns a folder of photos into a slideshow movie with pan-and-zoom, cross-fades, title slides and music. Runs locally on a Mac. | Double-click `Start Movie Maker.command`. Needs Python 3 and ffmpeg. |
| [WAV Share](WavPlayer/) | A small Node.js server and page for listening to WAV files, with token-protected uploads. | `npm install`, then `UPLOAD_TOKEN='a-long-secret' npm start`. Needs Node.js 18+. |

---

## How it's built

- Plain HTML, CSS and JavaScript.
- Sound is generated live with the **Web Audio API**. There are no audio samples to load.
- MIDI uses the **Web MIDI API** where available.
- Drawings and scopes use **Canvas**.
- Nothing is uploaded. Audio and microphone input stay in your browser. (Equilibrium's optional weather button sends a rounded location to a weather service.)

Older versions are kept next to newer ones on purpose, so you can compare how an idea developed.

## License

[MIT](LICENSE) © 2026 asc
