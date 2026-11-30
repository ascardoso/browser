# MIDI Chord Keyboard (88 keys)

A single-file, zero-dependency browser app that names the chord you are playing in real time and plays the notes through a built-in piano-style synth. Open `MIDI_Chord_Keyboard_88.html` in a modern browser. No build step, server, or internet connection is needed.

## What it does

- **Detects chords** from the held notes: a large chord name, other possible names ("also: ..."), and a chip for each note with its octave.
- **Takes input from** a hardware MIDI keyboard (Web MIDI), multi-touch or mouse on the on-screen piano, and the computer keyboard.
- **Shows a full 88-key piano (A0 to C8).** It scrolls sideways on narrow screens, starts centered on middle C, and follows notes played from MIDI or the computer keyboard if they are off screen.
- **Plays sound** with a Web Audio synth, which can be muted without affecting detection.

## Controls

| Control | What it does |
|---|---|
| **Connect MIDI** | Requests MIDI access. Choose one device or **All inputs** in the dropdown |
| **♯ / ♭** | Switches note and chord spelling between sharps and flats |
| **Sound** | Mutes or unmutes the synth |
| **Panic** | Immediately releases every note and the sustain pedal |

### Computer keyboard

| Keys | Action |
|---|---|
| `A S D F G H J K` | White keys, C D E F G A B C (starting at C4) |
| `W E T Y U` | Black keys |
| `Z` / `X` | Octave down / up (octaves 0 to 7) |
| `Space` | Sustain pedal (hold) |

### On-screen keyboard

- **Multi-touch:** each finger or pointer plays its own note, so you can play chords by touch.
- **Glissando:** drag across the keys and each one sounds as you reach it.

## Sustain pedal

A MIDI sustain pedal (CC 64) or the Space bar holds notes after you release their keys. Sustained notes keep sounding and **stay in the chord analysis** until the pedal is released. A "Sustain" badge in the header shows when it is down. MIDI *All Notes Off* messages (CC 123 and 120) silence everything immediately.

## Chord detection

Detection uses **pitch classes**, so octave and doubled notes do not matter.

1. Each held pitch class is tried as a root.
2. Its interval set is compared with **39 templates** and must match exactly.
3. A chord rooted on the lowest note beats an inversion, which is written as a slash chord (for example `C/E`). Otherwise simpler chords rank first.
4. Up to three alternative names are listed.

Templates cover:

- **Triads:** major, minor, diminished, augmented, sus2, sus4, power chord (`5`)
- **Sixths:** `6`, `m6`, `6/9`, `m6/9`
- **Sevenths:** `7`, `maj7`, `m7`, `m7♭5`, `dim7`, `mMaj7`, `7sus4`, `7♭5`, `aug7`, `7♯11`, `7♭13`
- **Added and extended:** `add9`, `madd9`, `add11`, `9`, `maj9`, `m9`, `9sus4`, `7♭9`, `7♯9`, `maj7♯11`, `11`, `m11`, `13`, `maj13`
- **Shell voicings (no fifth):** `7(no5)`, `m7(no5)`, `maj7(no5)`

Fallbacks: one pitch class shows the note name, two unmatched notes show the interval, and anything else shows "No standard chord found".

## Sound engine

Each note is a triangle wave plus three quiet detuned sine harmonics, through a velocity-scaled low-pass filter that closes over time, with a fast attack and a decay that is longer for low notes. MIDI velocity sets loudness (on-screen and computer keys use 100). All voices go through a compressor.

## Browser support

| Feature | Chrome / Edge / Opera | Firefox | Safari |
|---|---|---|---|
| Chord detection, touch and computer keyboards, sound | Yes | Yes | Yes |
| Hardware MIDI input | Yes | Only with an extension or setting | No |

Safari does not implement Web MIDI, so hardware MIDI cannot work there. This is a browser limit, not something the page can fix. Everything else works. If the page is in a sandboxed preview, open it in its own tab so MIDI permission is not blocked. Audio starts after your first interaction.

## Remaining limitations

- Chord detection is template-based. It covers common pop and jazz voicings but not every possible chord, and it does not use key context to choose spellings automatically (use the ♯ / ♭ button).
- The root is preferred to be the lowest note, so unusual voicings may name a different chord than you intended. Check the "also" line.
- Touch dragging on the keyboard plays notes rather than scrolling it. Scroll with the scrollbar, a trackpad, or by playing notes off screen.
- Sustain affects the chord display and the synth, but the synth's own decay is not pedal-shaped like a real piano's.
