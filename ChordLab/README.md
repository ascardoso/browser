# Chord Lab

Chord Lab is a chord progression builder that runs in your browser. Pick a key, tap chords onto a strip, rearrange them, and hear the result straight away. It comes with common progressions, and you can add your own chords and save your own progressions.

Everything is in one file, `index.html`, with no build step and no dependencies apart from two Google Fonts.

## Running it

- **Hosted:** open the Chord Lab artifact link on claude.ai.
- **Locally:** open `index.html` in any modern browser (Chrome, Edge, Firefox or Safari). You can open it straight from the file. It doesn't need a server.

Browsers only allow audio after you interact with the page, so the first sound plays when you click a pad or press Play.

## Features

### Key and chord palette
- **Key and mode:** choose one of 12 keys and major or minor. Note names switch between sharps and flats to suit the key.
- **In the key:** the seven chords that belong to the key. Turn on **7th chords** to swap the triads for their 7th versions (for example Cmaj7, Dm7, G7).
- **Borrowed & colour chords:** chords from outside the key that often sound good with it.
  - Major keys: iv, ♭VII, ♭VI, ♭III, V/V (II7), V/vi (III7), V/ii (VI7), Vsus4, Iadd9, ♭II
  - Minor keys: V, V7, IV, IV7, ♭II (Neapolitan), I (Picardy third), vii°7, im9, ♭VII7, Vsus4
- **Your chords:** chords you build yourself (see below).

Each pad shows the chord name and its Roman numeral.

### Colour coding
Chords are coloured by what they do in the key:

| Colour | Function | What it does |
|---|---|---|
| Blue | Tonic | Feels like home and resolved |
| Coral | Subdominant | Moves away from home |
| Gold | Dominant | Builds tension that wants to resolve home |
| Violet | Colour / borrowed | Comes from outside the key, or is an altered or suspended chord |

### Progression strip
- Tap a pad to add that chord to the end of the progression.
- Tap a chord in the strip to select it. You can then:
  - move it left or right, or drag it to a new spot
  - change how many beats it lasts (1–16)
  - duplicate or remove it
  - **swap it:** tap any pad and that chord replaces the selected one, keeping its length. This is a quick way to try substitutions.
- **Undo**, **Clear**, **Export MIDI** and **Copy as text**, which copies something like `C | G | Am | F`.

### MIDI export
**Export MIDI** saves the current progression as a standard MIDI file you can drag into a DAW (GarageBand, Logic, Ableton, FL Studio, Reaper and so on) or notation software.

- It plays back the same way as in the app: the same voicings and playing style (block, strum or arpeggio) at your current tempo.
- Chords are on **channel 1**, using the General MIDI instrument that matches your Sound setting (piano, electric piano, organ, steel guitar, strings or saw lead).
- If Bass is on, the bass is on **channel 2** (fingered bass).
- Each chord's name is added as a **marker**, so most DAWs show the chord names on the timeline.
- The file includes the tempo and a 4/4 time signature, at 480 ticks per beat.

**On claude.ai the `.mid` file comes inside a `.zip`**, because the artifact viewer only allows certain file types to be saved. Unzip it (double-click on most computers) to get the `.mid` file. If you open `index.html` locally, it saves a plain `.mid` file directly. Files are named after the key, for example `Chord Lab - C major.mid`.

### Playback
- **Play / Stop.** If a chord is selected, playback starts from that chord.
- **Tempo:** 50–180 bpm.
- **Style:** Block (all notes together), Strum (notes slightly staggered) or Arpeggio (eighth notes going up and back down).
- **Sound:** Piano (the default), Electric piano, Organ, Guitar, Strings or Synth. When you pick a sound, you hear the selected chord (or the key's home chord) played with it.
- **Loop** and **Bass** (adds the root note an octave or two lower).
- Chords are voiced so the notes move as little as possible from one chord to the next, so progressions sound smooth.
- The keyboard lights up the notes of the chord that's playing. Next to it you'll see the chord name, Roman numeral, chord type, the notes, and the bass note.

### Common progressions
Presets are stored as Roman numerals, so they work in whichever key you've chosen:

| Preset | Progression |
|---|---|
| Pop anthem | I – V – vi – IV |
| Sensitive / axis | vi – IV – I – V |
| '50s doo-wop | I – vi – IV – V |
| Jazz ii–V–I | ii7 – V7 – Imaj7 |
| 12-bar blues | I7 ×4, IV7 ×2, I7 ×2, V7, IV7, I7, V7 |
| Canon (Pachelbel) | I – V – vi – iii – IV – I – IV – V |
| Royal road | IVmaj7 – V7 – iii7 – vi |
| Mixolydian rock | I – ♭VII – IV – I |
| Andalusian cadence (minor) | i – ♭VII – ♭VI – V |
| Epic minor | i – ♭VI – ♭III – ♭VII |
| Dorian vamp (minor) | i7 – IV7 |
| Minor ii–V–i | iiø7 – V7 – i9 |

Loading a preset also sets major or minor to match it.

### Building your own chords
Pick a root note and a chord type, then press **Hear** to try it or **Add to my chords** to keep it.

Chord types: Major, Minor, Diminished, Augmented, Dominant 7, Major 7, Minor 7, Half-diminished, Diminished 7, Sus 2, Sus 4, Add 9, Major 6, Minor 6, Dominant 9, Minor 9, Major 9.

Custom chords are stored **relative to the key**. If you add A♭maj7 in C (a ♭VImaj7), it becomes E♭maj7 when you switch to G. To delete a custom chord, use the × on its pad.

### Saving progressions
Give the current progression a name and press **Save**. Saved progressions remember their key and mode. Click one to load it, or use × to delete it.

## Keyboard shortcuts

| Key | Action |
|---|---|
| `1`–`7` | Add that chord from the key (or swap it in, if a chord is selected) |
| `Space` | Play / Stop |
| `Backspace` / `Delete` | Remove the selected chord, or the last one if none is selected |
| `Ctrl+Z` / `⌘Z` | Undo |
| `Esc` | Deselect |
| `Enter` | Select or deselect the focused chord |

## Saving and storage

Your settings, the current progression, custom chords and saved progressions are kept in the browser's `localStorage` under the key `chordlab.v1`. That means:

- they stay in **this browser on this device** only
- clearing site data, or using a private window, removes them
- if storage isn't available, the app still works but won't remember anything

## How it works

- **Sound:** made entirely with the Web Audio API. No audio files are used. Each instrument in `INST` builds a note from simple oscillators:
  - **Piano:** triangle and sine overtones through a filter that gets darker as the note fades. Low notes ring longer.
  - **Electric piano:** FM synthesis (one sine wave bending another), which gives the bell-like attack.
  - **Organ:** stacked sine "drawbars" that hold at full volume.
  - **Guitar:** a sawtooth pluck through a filter that closes quickly.
  - **Strings:** two slightly detuned sawtooths with a slow fade-in.
  - **Synth:** the original triangle-wave sound.

  The bass is always a sine wave. Everything goes through a low-pass filter and a compressor.
- **Timing:** a lookahead scheduler queues notes about 150 ms ahead, so playback keeps steady time even if the page is busy.
- **How a chord is stored:** as `{ o, q, b }`, which means its distance in semitones from the key's root note, its chord type, and its length in beats. That's why changing key moves the whole progression into the new key.
- **MIDI and zip:** both files are written byte by byte in the page itself (a single-track MIDI file and a zip with no compression), so no libraries are needed. On claude.ai the file is saved through the artifact's `downloads` capability.
- **Voicing:** for each chord, the app tries different inversions and octaves within roughly D3–B4. It picks the one closest to the previous chord.

## Customizing

All the musical data is at the top of the script in `index.html`:

- `Q`: chord types (intervals, symbol, display name)
- `DIA`: the chords that belong to each mode
- `COL`: borrowed and colour chords for each mode
- `INST`: instrument sounds, written as `[display name, function that builds a note, how many seconds the note rings after it ends]`. Add an entry here and it shows up in the Sound menu.
- `PRE`: the preset progressions, written as `[semitones from root, chord type, beats]`

To add a preset, for example:

```js
P('My loop','major',[[0,'maj'],[4,'m'],[5,'maj'],[7,'7']]),
```

## Ideas for later

- Hints for which chord usually comes next
- Randomizing a progression
- Guitar chord diagrams
- A sampled piano made from real recordings
