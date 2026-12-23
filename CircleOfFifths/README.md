# Circle of Fifths

A playable circle of fifths for hearing the chords of every major and minor key, and why some of them want to move. A single HTML file with nothing to install. Its only outside request is for a Google Font, and it works without it.

**[Open it online](https://ascardoso.github.io/browser/CircleOfFifths/CircleOfFifths.html)**

## The wheel

- Click any chord to play it. Grey chords are outside the key, and they play too.
- Click the outer rim to change key. The new key turns to the top and the coloured shape stays put, because every key of the same kind has the same pattern.
- **Major / Minor** keeps the wheel where it is and moves home: C major and A minor share the same seven chords.
- **Natural / Harmonic** (minor only) compares the weak minor v with the major V you get by raising one note. The diminished chord on that raised note joins in too.
- **Fifths / Fourths** flips the direction of the wheel. **Play around the wheel** plays the home chord of all 12 keys in that direction.

| Colour | Function |
|---|---|
| Blue | Home |
| Yellow | Away |
| Red | Tension |

## Building chords

Switch between triads, 7ths, 9ths, 11ths and 13ths. The page shows every other note of the scale being picked, and lights the notes on a piano keyboard.

- **Stacked** plays the chord as it is built. **Smooth** moves the notes as little as possible from one chord to the next, and leaves some out of the bigger chords, as players do.
- **Together** or **Note by note**.
- Piano, electric piano or strings, all synthesized with the Web Audio API.

## Progressions

Seven presets for major and seven for minor, or build your own by playing a chord and pressing **Add**. They are stored as scale degrees, so you can change key while one plays. Tempo and loop are adjustable.

To compose in more depth or export MIDI, use [Chord Lab](../ChordLab/). For chords from outside the key, see [Altered Chords](../AlteredChords/) and [Chromatic Mediants](../ChromaticMediants/). To move from one key to another, see [Modulation](../Modulation/). To hear how each note travels between chords, see [Voice Leading](../VoiceLeading/).

## Why some chords want to move

Pairs of chords to play one after the other, such as V7 to I. Each names the notes that move and how far, in the key you've chosen.

## Keyboard shortcuts

| Key | Action |
|---|---|
| Number keys | Play the chords of the key |
| Left / right arrows | Turn the wheel |
| P | Play or stop the progression |

Your key, settings and progressions are remembered in your browser. On an iPhone, turn off silent mode if you hear nothing.
