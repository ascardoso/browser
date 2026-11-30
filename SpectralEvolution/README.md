# Spectral Evolution Lab

A single-file, zero-dependency browser experiment that synthesizes a flute-like tone and shows, live, what that sound looks like: its waveform, its frequency spectrum, and a scrolling spectrogram. Change the breath, pitch, vibrato and envelope controls while a note plays and watch and hear what changes.

Open `spectral-evolution-lab.html` in a modern browser. No build step, server, libraries or internet connection are needed. Start at a comfortable volume.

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
| **02 Live waveform** | The most recent block of output samples (8192 of them, roughly 170 ms at 48 kHz). It is not trigger-synced, so it may drift sideways rather than hold still. |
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
| **Breath pressure** | 0 to 100% | 62% | Scales the level of the harmonic tone and of the breath noise. |
| **Breath noise** | 0 to 100% | 18% | Amount of turbulent air noise. It is also scaled by breath pressure. |
| **Vibrato depth** | 0 to 100% | 12% | Pitch wobble. At 100% the fundamental moves by about 0.6% (roughly 10 cents) each way. |
| **Vibrato speed** | 2 to 8 Hz | 5.2 Hz | Rate of the wobble. |
| **Attack softness** | 20 to 900 ms | 180 ms | Linear fade-in time when a note starts. |
| **Release** | 80 to 1800 ms | 420 ms | Exponential fade-out time after releasing. |
| **Master level** | 0 to 100% | 55% | Overall loudness. |

## Signal chain

```
8 sine oscillators (n x f0) -> per-harmonic gains --+
                                                    +--> master gain -> analyser -> speakers
white noise loop -> high-pass filter -> noise gain -+

vibrato LFO --> added to every oscillator's frequency
```

- **Harmonic levels** are fixed at 1, 0.19, 0.075, 0.035, 0.018, 0.01, 0.006 and 0.004 for harmonics 1 to 8, then scaled by breath pressure and a slight pitch-dependent factor.
- **Noise filter**: a high-pass whose cutoff follows the pitch (650 Hz plus 1.5 times the fundamental), so higher notes get airier noise.
- **Envelope**: attack is a linear ramp to the master level. Release is an exponential decay whose time constant is one third of the release time, so the note is about 95% faded by the end of the release setting.

## Things to try

1. **Hear the noise.** Set breath noise to 0, then raise it. The spectrum fills in between the harmonics and the spectrogram gets a hazy background.
2. **Watch the harmonics.** Play a low pitch and note the evenly spaced harmonic peaks. Raise the pitch and they spread apart.
3. **Soft vs. sharp start.** Compare an attack of 20 ms with 900 ms. Watch the note appear on the spectrogram.
4. **Vibrato.** Raise depth and see the harmonic tracks wobble in the spectrogram. The effect is strongest on the lower tracks.
5. **Long release.** Set release to its maximum, play, release, and watch the energy fade.

## Accuracy notes and known limitations

- **It is physical-model-inspired, not a physical model.** The page says so, and the implementation is additive synthesis plus filtered noise. There is no simulated air jet, tube resonance or feedback loop.
- **Breath pressure acts mostly as loudness.** It scales every harmonic by the same factor, so it does not make the tone brighter the way blowing harder on a real flute does.
- **Vibrato offsets every harmonic by the same number of Hz**, rather than by the same proportion. Upper harmonics therefore move relatively less than they would for a real player.
- **Master level is read when a note starts.** Moving it during a held note does not change that note's loudness. Attack time is likewise read at note start and release time at note release.
- **Spectrogram direction.** The on-page caption says the newest sound is at the right and time moves rightward. In the code, the older image is shifted right and each new column is drawn at the left edge, so the newest sound actually appears at the left. To match the caption, scroll the image left and draw new columns at the right edge:

  ```js
  c.drawImage(cv.spec,1,0,w-1,h,0,0,w-1,h);
  c.putImageData(im,w-1,0);
  ```

- **Spectrogram history is cleared on resize**, because resizing a canvas erases it.
- **Pressing a "Try a note" button during a held note restarts the attack** from silence, which can click audibly.
- **The animation loop keeps running** after you stop, so the displays continue to show the fading signal and then silence.

## Technical notes

- Plain HTML, CSS and JavaScript in one file, wrapped in an IIFE with strict mode.
- Audio runs on the Web Audio API. The audio context is created on the first Play click, as browsers require a user gesture. `webkitAudioContext` is used as a fallback.
- Analyser: 8192-point FFT with a smoothing constant of 0.65. The spectrum and spectrogram show 0 to 8 kHz.
- The spectrogram adds one pixel column roughly every 38 ms.
- Canvases are sized to the device pixel ratio, capped at 2x, and the layout is responsive down to phone widths.
- Dark theme only. Controls have visible focus outlines and the canvases carry `aria-label`s.
- Works in current Chrome, Edge, Firefox and Safari.
