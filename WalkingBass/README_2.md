# Walking bass, live

A single-file web app that generates a jazz walking bass line over chord changes and plays it in the
browser, with a piano comping part and a ride cymbal. Drag the **Feel** sliders while it plays and you hear
the change at once. The **Line** sliders reshape the line from the current position.

The page describes itself as a rule-based generator after Seow and Wang (2026). This implementation has not been
checked against that paper, so treat the paper as the source for the original rules and this README as a description of
what the code does.

- One file: `Walking_bass__live_chord_comp.html` (about 22 KB, no build step, no dependencies)
- Sound is synthesized with the Web Audio API, so there are no samples to load
- Exports the current chorus as a Standard MIDI File

## Run it

Open `Walking_bass__live_chord_comp.html` in a current browser that supports the Web Audio API and press
**Play**. Browsers only start audio after a click, which is why nothing sounds until then.

The page loads two fonts (Newsreader and Instrument Sans) from Google Fonts. Offline, it falls back to
Georgia and the system font. Everything else works without a network.

The page follows the system light or dark setting automatically.

## What you see

- **Piano roll** of the generated line for one chorus, with the chord names across the top and a moving playhead.
  - Teal: a note that lands on a chord tone (arrival)
  - Dark: passing note
  - Amber: chromatic approach into the next chord
  - Grey: eighth-note skip
  - Outlined box: where a note sits on the straight grid. The filled box is where it actually sounds after swing and laid-back timing.
  - Small grey bar along the top: a piano comping hit
- **Now playing:** the current chord and the notes of the piano voicing.
- **Keyboard strip:** lights each note as it sounds. Amber is piano, teal is bass.

## Controls

| Control | What it does |
|---|---|
| **Play / Stop** | Starts from the top of the chorus. |
| **Chord form** | Presets: Bags' Groove (paper Ex. 1), Straight No Chaser, E♭ blues, Rhythm changes A, or Custom. |
| **Chord text box** | Your own changes (see syntax below). Editing it switches the form to Custom. |
| **New line** | Picks a new random seed and starts again from bar 1. |
| **Ride cymbal / Piano** | Turn the ride and hi-hat, or the piano, on or off. They also control what the MIDI export includes. |
| **Seed** | The same seed and the same chords always produce the same notes. Type a number to return to a line you liked. |
| **Export MIDI** | See "Exporting MIDI" below. |

When playing, a changed chord progression takes effect at the start of the next chorus. When stopped, it
takes effect immediately.

### Feel sliders (applied to every note as it is scheduled)

| Slider | Range | Default | Meaning |
|---|---|---|---|
| Tempo | 60-280 | 140 | Beats per minute |
| Swing ratio | 1-3 | 2.2:1 | Long-to-short ratio of swung eighths. 1 is straight. |
| Humanize | 0-2 | 1 | Amount of random timing, velocity and note-length variation |
| Laid-back | 0-40 ms | 12 ms | How far the bass sits behind the beat (varies by beat position) |
| Slide into notes | 0-1 | 0.3 | Chance that a note slides in from the previous one when they are within two semitones |

### Line sliders (applied when you release the slider, from the current position)

| Slider | Range | Default | Meaning |
|---|---|---|---|
| Root bias | 0-1 | 0.55 | How strongly chord roots are favored on arrival notes |
| Enclosures | 0-0.6 | 0.15 | Chance of a two-note enclosure (a step on one side, then a half step on the other) into the next chord |
| Eighth skips | 0-0.4 | 0.10 | Chance of splitting a quarter note into two eighths |
| Motif recall | 0-1 | 0.55 | Chance that a four-beat chord follows one of six stored melodic contours |
| Register arc | 0-12 st | 6 st | How far the line's centre pitch rises and falls over the chorus |
| Comp density | 0-1 | 0.60 | How many piano hits are played |

## Chord syntax

Bars are separated by `|`, and chords within a bar by spaces:

```
F7 | Bb7 | F7 | F7 | Bb7 | Bb7 | F7 | Am7 D7 | Gm7 | C7 | F7 D7 | Gm7 C7
```

A chord is a root (`A`-`G`, optionally followed by `b` or `#`) and a quality:

| You type | Meaning |
|---|---|
| `maj`, `M`, `^` or `Δ` (e.g. `Cmaj7`, `CM7`, `C^7`) | Major seventh |
| `m` or `-` (e.g. `Am7`, `A-7`) | Minor seventh |
| `m6` or `-6` (e.g. `Am6`) | Minor sixth |
| `m7b5` or `ø` | Half-diminished |
| `dim` or `o` | Diminished seventh |
| `6` (e.g. `Bb6`) | Major sixth |
| anything else (`7`, `9`, `13`, `sus4`, ...) | Dominant seventh |

So extensions and alterations are simplified: `C9`, `C13` and `Csus4` are all treated as `C7`, and
`Cm9` as `Cm7`.

Other rules:

- `%` repeats the previous chord in the same bar (`C7 % | F7`). At the start of a bar it is an error.
- **At most four chords per bar.** Bars with 1, 2, 3 or 4 chords split into 4, 2+2, 2+1+1 and 1+1+1+1
  beats. The page does not check this, and a bar with five or more chords produces invalid timing and breaks playback.
- Time signature is fixed at 4/4.
- Mistakes show a message such as `Unknown chord "H7"` or `Enter at least one bar`.

## How the line is built

For each chorus:

1. **Segments.** Each chord gets a span of beats, as above.
2. **Anchor notes.** The first note of every chord is chosen by weighted random choice among the chord tones
   in range (E1-C4, MIDI 28-60). The weights favor the root (Root bias), notes close to the previous note, and notes near
   a centre pitch that rises and falls across the chorus (Register arc, peaking about two thirds of the way through).
3. **Filling the beats.** The last beat before the next anchor is an approach note, usually a half step above or
   below the next target (sometimes an enclosure). The beats in between are found by a minimum-cost path through chord and scale tones
   that penalizes large leaps and distance from the register centre, and prefers chord tones on strong beats, plus a little
   randomness. Four-beat chords may follow one of six contour patterns (Motif recall).
4. **Eighth skips.** Some middle quarter notes are split into two eighths with a neighbor note.
5. **Piano.** A three-note voicing (third, seventh and ninth) is moved to the nearest notes of the previous voicing.
   Four-beat chords pick one of five short rhythms at random; shorter chords get a single chord. Comp density thins them out.
6. **Ride and hi-hat.** A fixed pattern, with the hi-hat on beats 2 and 4.

When you stop and restart, or press **New line**, the generator starts again from the seed. Playback uses a look-ahead
scheduler that runs every 25 ms and schedules about 250 ms ahead on the Web Audio clock.

The seed fixes the notes. The micro-timing, velocities, note lengths and slides use ordinary randomness, so they are different every time.

## Sound

Everything is generated in the browser:

- **Bass:** triangle, sine and sawtooth oscillators through a low-pass filter, with a short noise click for the attack
- **Piano:** a sine plus a triangle an octave up, with a decaying envelope
- **Ride and hi-hat:** band-passed and high-passed noise
- A compressor on the master output

## Exporting MIDI

**Export MIDI** writes the chorus currently on screen as a Standard MIDI File (format 1, 480 ticks per quarter note,
4/4, at the current tempo):

| Track | Channel | Contents |
|---|---|---|
| Conductor | - | Tempo and time signature |
| Bass | 1 | General MIDI program 33, Acoustic Bass |
| Piano | 2 | General MIDI program 5, Electric Piano 1 |
| Drums | 10 | Ride (note 51) and pedal hi-hat (note 44), only if "Ride cymbal" is on |

The export includes the current swing, laid-back timing and humanization, so two exports of the same line differ slightly in timing.
Turning **Piano** or **Ride cymbal** off leaves those tracks out.

How you get the file depends on where the page runs:

- **Inside Claude** (an artifact with file saving available): it saves a ZIP file that contains `walking-bass.mid`. Unzip it.
- **In an ordinary browser:** the file cannot be saved directly. Instead the page shows the MIDI file as **base64 text** in a box,
  with a message explaining how to decode it, for example `pbpaste | base64 -d > walking-bass.mid` on macOS.

To get a normal download in an ordinary browser, replace the handler on the `dl` button with something like this
(a suggested change, not part of the original file):

```js
document.getElementById('dl').onclick = () => {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([midi()], { type: 'audio/midi' }));
  a.download = 'walking-bass.mid';
  a.click();
  URL.revokeObjectURL(a.href);
};
```

## Customizing

Everything lives in the one script. The useful places to change:

| What | Where |
|---|---|
| Add chord forms | The `FORMS` object |
| Default slider values | The `P` object |
| Add or change sliders | The `SL` table (key, label, min, max, step, unit) |
| Bass range | `LO` and `HI` (MIDI note numbers, currently 28 and 60) |
| Centre pitch of the register | `ctr` in `P` (currently 43, G2) |
| Piano rhythms | The `CP` table |
| Melodic contours | The `CONT` table |
| Sounds | `bass()`, `piano()` and `perc()` (`bassOld()` is an unused earlier bass patch) |

## Known limitations

- A maximum of four chords per bar (see above)
- Chord vocabulary is simplified (extensions and suspensions become dominant sevenths)
- 4/4 only, one chorus length equal to the number of bars you enter
- The bass range is fixed at E1-C4
- Micro-timing is random, so exports are not reproducible
- Direct file saving depends on the Claude environment (see "Exporting MIDI")
