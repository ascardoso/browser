# Circle of Fifths

A playable circle of fifths for hearing the chords of every major and minor key, and why some of them want to move. A single HTML file with nothing to install. Its only outside request is for a Google Font, and it works without it.

The piano keyboard stays at the bottom of the window with the name of the chord, so you can watch the notes wherever you are on the page. On a computer, the wheel shrinks to fit above it.

**[Open it online](https://ascardoso.github.io/browser/CircleOfFifths/CircleOfFifths.html)**

## The wheel

- Click any chord to play it. Grey chords are outside the key. They play too, and the page says how each one relates to home.
- Click the outer rim to change key. The new key turns to the top and the coloured shape stays put, because every key of the same kind has the same pattern.
- **Major / Minor** keeps the wheel where it is and moves home: C major and A minor share the same seven chords.
- **Natural / Harmonic** (minor only) compares the weak minor v with the major V you get by raising one note. The diminished chord on that raised note joins in too.
- **Fifths / Fourths** flips the direction of the wheel.

| Colour | Function |
|---|---|
| Blue | Home |
| Yellow | Away |
| Red | Tension |

## Playing a key, and paths across the wheel

Choose **In key** under the wheel and press **Play all 7 chords** to hear every chord of the key in order, ending on home. In C major that is C, Dm, Em, F, G, Am, Bdim, C. It follows the chord size you choose, and in harmonic minor it uses the raised chords: Am, Bdim, C, Dm, E, F, G♯dim, Am.

The other choices are paths. The route is dotted on the wheel and fills in as the chords sound. Each path is one idea about harmony:

| Path | Idea | Starting in C major |
|---|---|---|
| Around | Modulation, when key changes are prepared | C, G, D, A and on through all 12 keys |
| Zigzag | Voice leading | C, Am, F, Dm, B♭ and on through all 24 major and minor chords |
| Triangle | Chromatic mediants, a major third apart | C, E, A♭, C |
| Square | Chromatic mediants, a minor third apart | C, E♭, F♯, A, C |
| Across | Altered chords and the tritone swap | G7, C, G7, D♭7, C (G7 with your altered notes) |

- **Around** moves the home chord from key to key. With triads chosen and key changes not prepared, it plays all 12 major triads, or all 12 minor ones. Tick **Prepare each key change** to make it a real modulation: a chord both keys share comes first, then the V7 of the new key, as in C, Em, D7, G. Those two chords make the new key feel like home. More in [Modulation](../Modulation/).
- **Zigzag** keeps two notes of each chord and moves the third. After 24 steps it is home again, an octave higher. Few songs follow the whole route, but plenty use a piece of it. More in [Voice Leading](../VoiceLeading/).
- **Triangle** and **Square** go to chords of the same kind as home, a third away and from outside the key. One note stays and two slide, so the change is surprising but smooth. The key centres of John Coltrane's "Giant Steps" are a major third apart, like the corners of the Triangle. More in [Chromatic Mediants](../ChromaticMediants/).
- **Across** swaps V7 for the chord opposite it. G7 and D♭7 both contain B and F, the two notes that pull towards C, so either can lead home. Jazz players often make this swap in a ii–V–I.

Voice leading explains the others. It is not a type of chord or progression, but how the notes travel between any two chords. Mediants sound smooth because one note stays, and the tritone swap works because B and F stay put.

Arrows above the piano show which notes move and which stay. They appear on the paths, in progressions with chords from outside the key, and on any chords when **Smooth** is chosen. In key shows them only with Smooth, and Around only with Smooth or with prepared key changes.

## Building chords

Switch between triads, 7ths, 9ths, 11ths and 13ths. The page shows every other note of the scale being picked, and lights the notes on a piano keyboard.

- **Stacked** plays the chord as it is built. **Smooth** moves the notes as little as possible from one chord to the next, and leaves some out of the bigger chords, as players do.
- **Together** or **Note by note**.
- Piano, electric piano or strings, all synthesized with the Web Audio API.

## Progressions

Seven presets inside the key for major and seven for minor, or build your own by playing a chord and pressing **Add**. They are stored as scale degrees, so you can change key while one plays. Tempo and loop are adjustable.

Four more presets use chords from outside the key:

| Progression | Idea | In C major | In A minor |
|---|---|---|---|
| Altered ii–V–I | Altered chords | Dm, G7(♭9), C | Bdim, E7(♭9), Am |
| Tritone swap | Altered chords | Dm, D♭7, C | Bdim, B♭7, Am |
| Chromatic mediant | Chromatic mediants | C, A♭, C | Am, Fm, Am |
| Key change and back | Modulation | C, Em, D7, G, Am, G7, C | Am, G, B7, Em, C, E7, Am |

To compose in more depth or export MIDI, use [Chord Lab](../ChordLab/). For chords from outside the key, see [Altered Chords](../AlteredChords/) and [Chromatic Mediants](../ChromaticMediants/). To move from one key to another, see [Modulation](../Modulation/). To hear how each note travels between chords, see [Voice Leading](../VoiceLeading/).

## Why some chords want to move

Pairs of chords to play one after the other, such as V7 to I. Each names the notes that move and how far, in the key you've chosen.

## Altering the chord that pulls home

Bend the 5th and 9th of V7 with **♭9**, **♯9**, **♭5** and **♯5**, or swap in the chord opposite. The bent notes sit naturally on that opposite chord, which is one reason the two can trade places:

| Altered note of G7 | Note | In D♭7 it is |
|---|---|---|
| ♭9 | A♭ | the 5th |
| ♯9 | A♯ | the 13th |
| ♭5 | D♭ | the root |
| ♯5 | D♯ | the 9th |

Your choice is also used by the altered progression, by Across, and by Around when key changes are prepared. For other ways to alter a chord, see [Altered Chords](../AlteredChords/).

## Keyboard shortcuts

| Key | Action |
|---|---|
| Number keys | Play the chords of the key |
| Left / right arrows | Turn the wheel |
| P | Play or stop the progression |

Your key, settings and progressions are remembered in your browser. On an iPhone, turn off silent mode if you hear nothing.
