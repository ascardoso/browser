# Spectral Evolution Lab

A single-file, zero-dependency browser experiment that synthesizes a flute-like tone and shows, live, what that sound looks like: its waveform, its frequency spectrum, and a scrolling spectrogram. Change the breath, pitch, vibrato and envelope controls while a note plays and watch and hear what changes.

Open `spectral-evolution-lab-v2.html` in a modern browser. No build step, server, libraries or internet connection are needed. Start at a comfortable volume.

## What it is

An educational synth built from three ingredients:

1. **A harmonic tone**: eight sine oscillators at 1x to 8x the pitch, with fixed relative levels that fall off quickly (the fundamental dominates).
2. **Breath noise**: looped white noise, high-pass filtered, mixed in at an adjustable level.
3. **Vibrato**: a slow low-frequency oscillator (LFO) that nudges the pitch up and down.

A master volume envelope (attack, sustain, release) shapes each note. The output is analyzed by a Web Audio `AnalyserNode`, and that analysis drives all three displays.

## How to use it

1. Click **Play note**. The note blooms in over the attack time and sustains until you release it.
2. Click the same button (now **Release note**) to let it fade, or **Stop** for a quick cut-off.
3. Adjust any slider while a note is sounding. Most changes are smoothed and heard immediately.
4. Click **G4**, **A4**, **C5** or **E5** under "Try a note" to set the pitch and start a note in one step.

## Displays

| Display | What it shows |
|---|---|
| **01 Spectrogram** | Frequency (vertical, 0 to 8 kHz, linear, low at the bottom) against time. Brighter means more energy. Horizontal tracks are the fundamental and its harmonics. |
| **02 Live waveform** | A trigger-synced slice of the output (1024 samples, roughly 21 ms at 48 kHz) starting at a rising zero crossing, so the shape holds steady. |
| **03 Live frequency spectrum** | A bar-style snapshot of the frequencies present right now, 0 to 8 kHz. |

Three readouts sit under the spectrum:

- **Fundamental**: the pitch slider value in Hz.
- **Breath noise**: the noise slider value.
- **Note state**: Ready, Sustain or Release.

The first two come from the controls, not from analyzing the audio. The waveform, spectrum and spectrogram do come from the real output.

## Controls

| Control | Range | Default | Effect |
|---|---|---|---|
| **Pitch** | 220 to 880 Hz (A3 to A5) | 440 Hz | Continuous, not snapped to notes. The label shows the nearest note name. Changes glide briefly. |
| **Breath pressure** | 0 to 100% | 62% | Louder and brighter: scales overall level and boosts upper harmonics faster than the fundamental. Also scales breath noise. |
| **Breath noise** | 0 to 100% | 18% | Amount of turbulent air noise. It is also scaled by breath pressure. |
| **Vibrato depth** | 0 to 100% | 12% | Pitch wobble. At 100% every harmonic moves by about 0.6% of its own frequency (roughly 10 cents) each way. |
| **Vibrato speed** | 2 to 8 Hz | 5.2 Hz | Rate of the wobble. |
| **Attack softness** | 20 to 900 ms | 180 ms | Linear fade-in time when a note starts. |
| **Release** | 80 to 1800 ms | 420 ms | Exponential fade-out time after releasing. |
| **Master level** | 0 to 100% | 55% | Overall loudness. Adjustable live, even during a held note. |

## Signal chain

```
8 sine oscillators (n x f0) -> per-harmonic gains --+
                                                    +--> master gain -> analyser -> speakers
white noise loop -> high-pass filter -> noise gain -+

vibrato LFO --> per-harmonic depth, added to each oscillator's frequency
```

- **Harmonic levels** are fixed at 1, 0.19, 0.075, 0.035, 0.018, 0.01, 0.006 and 0.004 for harmonics 1 to 8, then scaled by breath pressure (overall level plus a brightness tilt that grows with harmonic number) and a slight pitch-dependent factor.
- **Noise filter**: a high-pass whose cutoff follows the pitch (650 Hz plus 1.5 times the fundamental), so higher notes get airier noise.
- **Envelope**: attack is a linear ramp to the master level. Release is an exponential decay whose time constant is one third of the release time, so the note is about 95% faded by the end of the release setting.

## Things to try

1. **Hear the noise.** Set breath noise to 0, then raise it. The spectrum fills in between the harmonics and the spectrogram gets a hazy background.
2. **Watch the harmonics.** Play a low pitch and note the evenly spaced harmonic peaks. Raise the pitch and they spread apart.
3. **Soft vs. sharp start.** Compare an attack of 20 ms with 900 ms. Watch the note appear on the spectrogram.
4. **Vibrato.** Raise depth and see the harmonic tracks wobble in the spectrogram. The effect is strongest on the lower tracks.
5. **Long release.** Set release to its maximum, play, release, and watch the energy fade.
6. **Blow harder.** Sweep breath pressure from low to high and watch the upper harmonic tracks brighten.

## What changed from the first version

- **Spectrogram direction fixed.** New sound now appears at the right edge and time scrolls left, matching the on-page caption. The image is also copied pixel for pixel instead of being rescaled each frame, so it stays sharp.
- **Master level is live.** Moving it during a held note changes that note's loudness (during the attack it adjusts the ramp's target).
- **Breath pressure now changes timbre.** Harder breath brightens the tone by boosting upper harmonics faster than the fundamental, as well as making it louder.
- **Vibrato is proportional.** Each harmonic is modulated by the same percentage of its own frequency, so the harmonic ratios stay intact.
- **Waveform is trigger-synced.** It starts at a rising zero crossing and shows 1024 samples, so the shape holds steady.
- **No click when retriggering.** Pressing a "Try a note" button during a held note restarts the attack from the current level instead of from silence.
- **Footer wording** now describes the instrument accurately.

## Known limitations

- **It is additive synthesis, not a physical model.** There is no simulated air jet, tube resonance or feedback loop. It is a harmonic tone plus filtered noise, shaped by simple rules.
- **Attack time is read when a note starts and release time when it is released.** Changing them mid-note affects the next start or release.
- **The Fundamental and Breath noise readouts show slider values**, not measurements from the audio.
- **Spectrogram history is cleared on resize**, because resizing a canvas erases it.
- **The waveform trigger can jitter** at high noise levels, when the zero crossing is ambiguous.
- **The animation loop keeps running** after you stop, so the displays show the fading signal and then silence.

## Technical notes

- Plain HTML, CSS and JavaScript in one file, wrapped in an IIFE with strict mode.
- Audio runs on the Web Audio API. The audio context is created on the first Play click, as browsers require a user gesture. `webkitAudioContext` is used as a fallback.
- Analyser: 8192-point FFT with a smoothing constant of 0.65. The spectrum and spectrogram show 0 to 8 kHz.
- The spectrogram adds one pixel column roughly every 38 ms.
- Canvases are sized to the device pixel ratio, capped at 2x, and the layout is responsive down to phone widths.
- Dark theme only. Controls have visible focus outlines and the canvases carry `aria-label`s.
- Works in current Chrome, Edge, Firefox and Safari.
