# MIDI Chord Keyboard

A single-file, zero-dependency browser app that listens to the notes you play and names the chord in real time. Play on a MIDI keyboard, click the on-screen piano, or use your computer keyboard. Whatever you hold down is identified as a chord (with slash-chord bass notes and alternative names) and also played back through a built-in piano-style synth.

Open `MIDI Chord Keyboard.html` in a modern browser. No build step, server, or internet connection is needed.

## What it does

- **Detects chords** from the notes currently held, showing the best name in large type, other possible names underneath, and the individual notes (with octave) as chips.
- **Accepts three kinds of input:** a hardware MIDI keyboard (Web MIDI), mouse or touch on the on-screen keyboard, and the computer keyboard.
- **Makes sound** using a small Web Audio synth, so it works as a standalone instrument too. Sound can be toggled off if you only want the analysis.
- **Highlights the keys** you are holding on a piano display spanning C2 to C7.

## How to use it

1. Click **Connect MIDI** and allow access when the browser asks. The status line shows which devices are being listened to.
2. Pick a specific device from the dropdown, or leave it on **All inputs**.
3. Play some notes. The chord name updates as you press and release keys.
4. No MIDI device? Click the on-screen keys, or use the computer keyboard.

### Computer keyboard layout

| Keys | Notes |
|---|---|
| `A S D F G H J K` | White keys, C D E F G A B C |
| `W E T Y U` | Black keys, C♯ D♯ F♯ G♯ A♯ |
| `Z` / `X` | Shift down / up one octave (range 0 to 7, starts at octave 4, so `A` = C4) |

Several computer keys can be held at once, so you can play chords from the keyboard.

## Chord detection

Detection works on **pitch classes**, so the octave and doubling of notes do not matter. For example, C-E-G and C-G-E-C-G all read as C.

1. Every held pitch class is tried as a possible root.
2. For each root, the set of intervals above it is compared against a library of **29 chord templates**:
   - Triads: major, minor, diminished, augmented, sus2, sus4, power chord (`5`)
   - Sixths: `6`, `m6`, `6/9`
   - Sevenths: `7`, `maj7`, `m7`, `m7♭5`, `dim7`, `mMaj7`, `7sus4`, `7♭5`, `aug7`
   - Added and extended: `add9`, `madd9`, `9`, `maj9`, `m9`, `7♭9`, `7♯9`, `maj7♯11`, `11`, `13`
3. A match must use exactly the same set of pitch classes as the template.
4. Matches are ranked. A chord whose root is the **lowest note** beats an inversion, which is written as a slash chord (for example `C/E`). Ties are broken by template order, which favors simpler chords first.
5. The top result is shown large. Up to three other interpretations appear as "also: ...". For example, a C6 and an Am7 contain the same notes, so one shows as the alternative to the other.

Special cases:

- **One pitch class** (a single note or octaves): shows the note name, labeled "single note" or "octave".
- **Two notes with no matching template:** shows both note names and the interval between them (for example "perfect 4th").
- **Three or more notes with no match:** shows "No standard chord found".

## Sound engine

Each note is a small additive voice built with the Web Audio API:

- A triangle wave at the fundamental plus three quiet sine harmonics (2nd, 3rd, 4th), each slightly detuned for warmth.
- A low-pass filter that starts bright and closes over time, with the brightness scaled by velocity.
- A fast attack, a quick drop to a sustain level, then a long decay. Lower notes ring longer than higher ones.
- Velocity from MIDI (or a fixed value of 100 for on-screen and computer keys) controls loudness.
- All voices pass through a compressor, so large chords do not clip.

The **Sound** button mutes and unmutes the synth without affecting chord detection.

## Browser support

| Feature | Chrome / Edge / Opera | Firefox | Safari |
|---|---|---|---|
| Chord detection, on-screen and computer keyboard, sound | Yes | Yes | Yes |
| Hardware MIDI input (Web MIDI) | Yes | Only with a browser extension or setting | No |

If the page is embedded in a preview or sandboxed frame, the browser may block MIDI permission. Open the page in its own tab if that happens. Audio starts after your first interaction (a click, key press, or Connect MIDI), as browsers require.

## Known limitations

- **Sustain pedal is ignored.** Only note on and note off messages are handled.
- **One on-screen key at a time.** The mouse or touch keyboard plays a single note per pointer, with no multi-touch chords or glissando. Use MIDI or the computer keyboard for chords.
- **All Notes Off (MIDI CC 123 and 120)** clears the display, but notes already sounding may fade out on their own rather than stopping instantly.
- **Display range is C2 to C7.** Notes outside this range still sound and still count toward the chord, but have no key to light up.
- **Chord naming is template-based.** It covers common jazz and pop voicings but not every possible chord, and it does not use key or context to choose between enharmonic spellings (all accidentals are shown as sharps).
- **Chord names favor the lowest note as the root.** Ambiguous voicings may show a different name than you intended; check the "also" line.

## Technical notes

- Plain HTML, CSS, and JavaScript in one file, with no libraries.
- Supports light and dark themes through `prefers-color-scheme`.
- Responsive layout, with a horizontally scrollable keyboard on narrow screens.
- The chord display is an `aria-live` region, so screen readers announce changes.
