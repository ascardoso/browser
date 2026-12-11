# Changes coach

A patient piano practice page for jazz chord changes. You type in a tune's chords, play them on a MIDI keyboard (or the on-screen keys), and the page listens. It only offers help after you've had plenty of time to think, and nothing is ever marked "wrong".

It's a single HTML file with no install, no account and no server.

- **Saved page:** https://claude.ai/artifact/7jeYZHTiE6itsC31R42AtG
- **Local copy:** `Changes coach.html`

---

## Getting started

1. Open `Changes coach.html` in **Google Chrome** or **Microsoft Edge** on your computer.
   Safari and phone browsers don't support MIDI on web pages, but the on-screen keys still work there.
2. Plug in your MIDI keyboard and click **Connect MIDI keyboard**. Allow MIDI access when Chrome asks.
   If you have several MIDI devices, pick one from the list that appears, or leave it on "All inputs".
3. Open **Changes and settings**, type or load some changes, and click **Use these changes**.
4. Start playing.

**No keyboard?** Click the on-screen keys, or use your computer keys:

| Computer key | Note |
|---|---|
| A W S E D F T G Y H U J K | C up to the next C (white and black keys) |
| Z / X | Octave down / up |

The fonts load from the internet. Offline, the page still works and falls back to standard fonts.

---

## Entering chord changes

Type the chords in the **Changes** box, with bars split by `|`:

```
Dm7 G7 | Cmaj7 | Gm7 C7 | Fmaj7 |
```

- Two chords in one bar share the bar. In 4/4 each gets two beats.
- Flats and sharps can be typed as `b` and `#` (`Bbmaj7`, `F#m7b5`) and are displayed as ♭ and ♯.
- Slash chords (`C7/E`) are accepted. The bass note is ignored for checking.
- If a chord symbol isn't recognised, the page says so and treats it as a major triad.

**Recognised chord types** include: major, `maj7` / `M7` / `Δ`, `6` / `69`, `m` / `-`, `m7`, `m6`, `mMaj7`, `m7b5` / `ø`, `dim` / `dim7` / `°7`, `7` and its altered forms (`7b9`, `7#9`, `7#11`, `7b13`, `7alt`, `9`, `11`, `13`…), `7sus4` / `sus`, and `aug` / `+` / `7#5`.

**Built-in drills:** ii–V–I in C, F and B♭; Blues in F; Half-step dominants; Minor ii–V–i. These are generic practice progressions. For a real tune, type in its changes from your lead sheet.

Your changes and settings are remembered in this browser between visits.

---

## What counts as "playing the chord"

Choose under **What counts as playing the chord**:

| Goal | Notes needed |
|---|---|
| **Guide tones** (default) | 3rd and 7th |
| **Shell** | Root, 3rd and 7th |
| **Every chord tone** | All chord tones (e.g. root, 3rd, 5th, 7th) |

Notes can be played in any octave, in any order, as a block chord or arpeggiated. Extra notes don't stop a chord from counting.

---

## The two modes

### Wait for me (default)

The page waits on each chord until you've played it, then says "Nice ✓" and moves on when you let go of the keys.

- **Patience:** no hint appears until the **Wait before any hint** time has passed (20 seconds by default, adjustable from 5 to 60) **and** you've stopped playing for a couple of seconds. It never interrupts you mid-phrase.
- **Hints:** the missing chord tones light up in **blue** on the keys nearest your hand, with their names.
- **Outside notes:** a note outside the chord gets a soft **coral** mark and a reminder that it can still work as a passing note. Common tensions (9ths, 11ths, 13ths, altered notes on dominants) are never flagged.
- **Buttons:** **Back**, **Skip**, **Start over**, and **Show me now** for an instant hint. You can also click any chord in the strip at the top to jump to it.

### Play along at a tempo

The changes run at a set tempo while you play.

- **Tempo:** 40–220 BPM (80 by default), with 4, 3 or 2 beats per bar.
- **Count-in:** one bar of clicks before the changes start. Beat dots in the chord box show where you are in the bar.
- **Options:**
  - **Click:** a click on every beat, accented on the downbeat.
  - **Chord sound:** each backing chord plays softly when it changes.
  - **Loop:** repeat the changes. Each pass starts with a clean slate.
  - **Show backing notes:** light up the backing chord's notes on the keys, with names, plus a "Backing: D · F · C" line. Untick it to work the changes out by ear.
- **Feedback:** nothing is marked while it plays. A chord completed in time gets "In time ✓". A chord you haven't completed in time on two passes shows its tones from then on.

Press **Start** to begin and **Stop** to end.

---

## Sound

All sound is made in the browser. Nothing is downloaded.

- **On-screen and computer keys** play a piano-like tone. Turn it off with **Sound for on-screen and computer keys** (useful if your MIDI keyboard makes its own sound).
- **Show me now** plays the chord as a quick roll (root in the bass, the goal's tones above), then plays the notes you're missing one at a time while their keys light up. Turn this off with **"Show me now" plays the chord, then the notes I'm missing**.
- **Automatic hints are silent**, so the page never plays over you while you're thinking.

The piano sound is synthesised, so it's closer to an electric piano than a recorded grand. Your MIDI keyboard's own notes are not played by the page.

---

## Colours on the keyboard

| Colour | Meaning |
|---|---|
| Dark grey key | A note you're holding |
| Blue band with a name | A suggested missing chord tone (hint) |
| Light blue key with a name | A note currently sounding from the page (backing chord or hint playback) |
| Grey key with a blue outline | You're holding a note the backing chord is also sounding |
| Coral band | A note outside the chord |

---

## Session record

The row at the bottom tracks the current session:

- chords played (or made in time on this pass, in play-along mode)
- chords completed without any hint
- average time per chord
- which chords needed a hint

In the chord strip, finished chords turn grey and a small blue dot marks the ones that needed a hint.

---

## Troubleshooting

**"This browser doesn't offer MIDI"**
Use Chrome or Edge on a computer. Safari and iPhone/iPad browsers don't support web MIDI.

**"MIDI access was refused here"**
Open the page on its own in a Chrome tab (the local file, or the saved page in its own tab) rather than inside the chat's side panel, and allow MIDI when asked.

**Keyboard connected but nothing happens**
Check that the right input is selected in the list next to the Connect button. Make sure no other program has taken exclusive control of the MIDI interface.

**No sound from the page**
Browsers only allow sound after you click something on the page. Click a key or a button first, and check that your Mac's volume is up.

**Notes stuck lit**
Click **Start over**, or send "All notes off" from your keyboard.

---

## Files

| File | What it is |
|---|---|
| `Changes coach.html` | The whole app: page, styles and code in one file |
| `README.md` | This guide |

Settings are kept in the browser's local storage under keys starting with `cc_`. Clearing site data for the page resets them.

---

## Limits and possible next steps

- The page hears only MIDI from your keyboard, not audio from a microphone or a recording.
- Timing isn't graded beyond whether a chord was completed within its bar.
- Possible additions: following a MIDI file of a tune (melody and changes), saving several tunes by name, and a per-bar practice history across sessions.
