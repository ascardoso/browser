# Virtual Analog Lab

A single-file, zero-dependency browser demo that synthesizes a classic analog-style sound and lets you see, in real time, how two common digital-audio modeling choices change it. Open `Virtual Analog Lab.html` in a modern browser, click **Start audio**, and play.

## What it is

A monophonic synth voice built from:

1. **A sawtooth oscillator**, in either a naive or an anti-aliased (PolyBLEP) form.
2. **A four-stage ladder low-pass filter** with resonance feedback, in either an ideal linear or a saturating (tanh) form.
3. **An envelope** that opens the filter cutoff when a note is struck and decays over about 0.35 seconds.
4. **A live spectrum analyzer and oscilloscope**, so every change is visible as well as audible.

All audio is computed sample by sample in JavaScript. There are no samples, libraries, or network requests.

## How to use it

1. Turn your volume down, then click **Start audio**. Browsers require a user gesture before audio can begin. Pressing a key also starts audio.
2. Play notes with the on-screen keys (one octave, C to C, starting at C3 = 130.81 Hz) or your computer keyboard:

   ```
   A W S E D F T G Y H U J K
   ```

3. Tick **Hold note** to sustain a note while you adjust controls.

## Controls

| Control | Range | Effect |
|---|---|---|
| **Cutoff** | 40 Hz to 8 kHz (exponential) | Base cutoff frequency of the filter |
| **Resonance** | 0 to 4.2 | Feedback amount. Around 4 the ladder self-oscillates |
| **Drive** | 1x to 10x | Input gain into the filter. Only audible in Ladder mode |
| **Envelope to cutoff** | 0 to 100% | How far the envelope sweeps the cutoff on each note (up to 7x the base) |
| **Oscillator** | Naive saw / PolyBLEP saw | Switches anti-aliasing off or on |
| **Filter model** | Ideal (linear) / Ladder (saturating) | Switches tanh nonlinearity off or on |

## What the displays show

- **Spectrum** (40 Hz to 20 kHz, log scale, 100 dB range). Harmonics appear as evenly spaced peaks. The "grass" between them in naive mode is aliasing.
- **Waveform**. A triggered view of the output. Flat tops indicate the filter stages are saturating.

## Things to try

1. **Hear aliasing.** Hold a low note and toggle Naive vs. PolyBLEP. The noise floor between the harmonics drops noticeably with PolyBLEP.
2. **Self-oscillation.** With Ladder on, set resonance to 4.2 and sweep the cutoff down. The filter rings at its own pitch with no input.
3. **Linear vs. nonlinear.** Switch to Ideal. Resonance is clamped at 3.9 to stay stable, drive no longer has any effect, and the waveform never flattens.

## How it works

### Oscillator
The naive sawtooth is `2*phase - 1`. Its discontinuity produces harmonics above the Nyquist frequency, which fold back down as inharmonic aliasing. The **PolyBLEP** option subtracts a small polynomial correction around each discontinuity, a cheap way to approximate a band-limited step.

### Filter
Four one-pole low-pass stages in series, with the last stage's output fed back to the input scaled by the resonance amount (the structure of a Moog-style ladder). The cutoff coefficient is `g = 1 - exp(-pi * fc / sr)`.

- **Ladder (saturating):** `tanh` is applied at the input and between stages, modeling transistor-style soft clipping. This tames the resonance peak, adds harmonics, and lets the filter self-oscillate at a bounded amplitude.
- **Ideal (linear):** The same structure without `tanh`.

The filter runs at **2x oversampling** (two iterations per output sample) to reduce error.

### Envelope and amplitude
A one-pole envelope rises while a key is held and decays exponentially on release, modulating the cutoff. A separate smoothed amplitude gate avoids clicks on note on and off.

### Audio plumbing
- The DSP lives in a single function, `makeDSP(sampleRate)`.
- It runs in an **AudioWorklet** when available (loaded from an in-memory Blob URL). If that fails, it falls back to a `ScriptProcessorNode` on the main thread.
- Output passes through an `AnalyserNode` (4096-point FFT) that feeds the two canvas displays, then through a gain stage to the speakers.

## Known limitations

- **Delayed feedback.** The resonance feedback uses the previous sample's output, which introduces a small error. 2x oversampling softens it, but production filters solve the feedback loop exactly (for example with zero-delay-feedback techniques).
- **Monophonic.** The last key pressed sets the pitch.
- **One octave** of keys, fixed at C3 to C4.
- Output is hard-clipped to the range -1 to 1 as a safety measure.

## Requirements

- A modern browser with the Web Audio API (Chrome, Edge, Firefox, Safari).
- No build step, server, or internet connection needed. Just open the file.

## Customization notes

- Both light and dark themes are supported via `prefers-color-scheme`.
- The layout is responsive and touch-friendly, with pointer events on the keys.
- To change the base pitch of the keyboard, edit the `130.81` constant in the keyboard section.
