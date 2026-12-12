# Movie Maker

Turns a folder of photos into a slideshow movie with the slow pan-and-zoom
"Ken Burns" effect, soft cross-fades, optional opening and closing text slides,
and music. Everything runs on your own Mac; nothing is uploaded anywhere.

---

## Starting and stopping

- **Start:** double-click **`Start Movie Maker.command`**. A Terminal window opens
  and your browser shows the Movie Maker page (http://127.0.0.1:8765).
- **Stop:** close that Terminal window (or press Ctrl-C in it).
- If macOS says the file can't be opened, right-click it and choose **Open**.
- Keep the Terminal window open while you use the page — it is the server
  that does the work.

### What you need

- **Python 3** — Apple's (comes with the Xcode Command Line Tools; macOS offers
  to install them the first time something needs `python3`) or one from python.org.
  Homebrew is not required.
- **ffmpeg** — must be findable on your Terminal
  path. The launcher reads your zsh settings to use the same path as Terminal,
  and also checks `/opt/homebrew/bin`, `/usr/local/bin`, `/opt/local/bin`,
  `~/bin` and `~/.local/bin`. When it starts it prints which ffmpeg and ffprobe
  it is using. If it still says "can't find ffmpeg", run `which ffmpeg` in
  Terminal and add that folder to the `PATH` line in `Start Movie Maker.command`.
  ffprobe is optional; Movie Maker uses it if present, otherwise ffmpeg alone.

### First launch

The first launch takes a minute: it creates a private Python environment at
`~/.movie-maker-venv` (a hidden folder in your home folder) and installs
Pillow, NumPy and OpenCV into it with that environment's own `pip` (about
150–200 MB). This keeps Movie Maker's libraries separate from any other
Python projects. Later launches skip straight to starting the app.

---

## Using the page

### Photos

- **Reorder:** drag a photo to a new spot. The numbers show the movie order.
- **Leave a photo out:** click **✕** on it. It turns grey and says "removed".
  Click **↺** to put it back. Photos are never deleted or moved on your disk.
- **See a photo full size:** click it. Click again or press Esc to close.
- **Sort by name:** puts photos back in file-name order (numbers sorted
  naturally, so "Scan 3" comes before "Scan 10"). A photo named **First** is
  always put first and one named **Last** always last.
- **Include all:** puts every left-out photo back.
- **New photos** added to the folder appear the next time you load the page —
  at the end, or just before a "Last" photo.

### Text slides

- **Opening slide** and **Closing slide** boxes: type the text; each line break
  becomes a line on screen. The text sizes itself to fit. Leave a box empty to
  skip that slide.
- **Heart under closing text:** adds a red heart below the closing message.
- The opening slide shows for about 5.5 s, the closing slide about 7 s.

### Music

- The **Music** list shows every audio file sitting directly in the photo folder
  (not in subfolders), with its length: `.m4a`, `.mp3`, `.aac`, `.wav`,
  `.aif/.aiff`, `.flac`. To add a song, drop the file into the folder and reload
  the page.
- Songs must be **DRM-free**. iTunes purchases and iTunes Match tracks work;
  Apple Music downloads are copy-protected and won't.
- **— No music —** makes a silent movie.

### How long the movie is

Choose under the music list:

- **Song sets the length** — the movie lasts exactly as long as the song, and
  the time is shared out evenly among the photos. Removing photos makes each
  remaining photo stay longer; it does *not* shorten the movie. The info line
  suggests a song length that would give about 5 s per photo. If a song is too
  short for the number of photos, Movie Maker asks you to remove photos or
  pick a longer song.
- **Photos set the length** — you choose **Seconds per photo**, and the movie
  ends when the photos end. If the song is longer, the music fades out over the
  last few seconds; if it is shorter, it starts over until the end (the restart
  is a plain cut, not a blend).

The info line under the controls always shows the number of photos, seconds per
photo and total length, and updates as you make changes.

### Making the movie

1. Set the **Movie file name** (it is saved in the photo folder).
2. Press **Create movie**. A progress bar shows how far along it is; **Cancel**
   stops it.
3. When it finishes: **▶ Play movie** opens it, **Show in Finder** shows the file.

A movie with the same name is only replaced once the new one is complete, so a
cancelled or failed run never damages your previous movie. Every render starts
from scratch from the original photos, so quality never degrades.

Your choices (order, removed photos, text, music, settings) save automatically
in `project.json` and are there next time.

---

## What the movie looks like

- 1920×1080 (1080p), 30 frames per second, H.264 video, AAC 256 kbps audio —
  a standard `.mp4` that plays on Macs, iPhones, most smart TVs and Blu-ray players.
- Each photo slowly zooms (alternating in and out, about 15%) with a gentle
  drift, usually toward the upper part of the picture where faces tend to be.
- Wide photos fill the screen. Upright or narrow photos are shown whole on a
  blurred, darkened copy of themselves, so no heads get cut off.
- Photos are turned upright automatically using their camera orientation data.
- 1.2 s cross-fades between photos; the movie fades in from black and out to black.
- Text slides use Georgia Italic on a warm dark background.

---

## Tips

- Around **5–6 seconds per photo** feels relaxed without dragging.
- Pick a song whose length is close to the info line's suggestion, or switch to
  **Photos set the length**.
- To control which photo opens and closes the movie, name them **First** and
  **Last**.
- Render a quick test with a few photos and **Photos set the length** at 2 s
  if you just want to check the look.

## Sharing the movie

- **USB stick to a TV** (best for family TVs, including in Brazil): format the
  stick as **MS-DOS (FAT)** with **Master Boot Record** in Disk Utility (this
  erases it), copy just the `.mp4` to the top level, eject properly, then pick
  the USB/Media source on the TV.
- **iCloud Drive link:** put the movie in iCloud Drive, Control-click → Share →
  Collaborate, set "Anyone with the link" and "View only", then Copy Link.
- **DVD:** a regular DVD player needs a DVD-Video disc, not a copied `.mp4`.
  Use an app such as Burn (Video → DVD-Video) or DVDStyler; choose NTSC for the
  US. Most Brazilian players also accept NTSC discs.

---

## Troubleshooting

- **"Address already in use"** — Movie Maker is already running in another
  Terminal window. Use its browser tab, or close that window first.
- **Page says it lost connection** — the Terminal window was closed; start it again.
- **"can't find ffmpeg" / "Could not read the length of …"** — ffmpeg
  isn't on the path; see *What you need* above.
- **Changes to the program don't show up** — after updating `movie_maker.py`,
  close the Terminal window and start again. After updating only
  `movie_maker.html`, just reload the page (⌘R).
- **Python was upgraded and Movie Maker won't start** — delete the hidden
  folder `~/.movie-maker-venv` (press ⌘⇧. in Finder to see hidden files) and
  start again; it rebuilds itself.
- **Port:** the app uses port 8765 and only accepts connections from your own
  Mac. No firewall changes are needed.
- **A TV won't play the movie** — some older TVs only play up to 720p; a smaller
  copy can be made for those.

---

## Using it for another photo folder

Copy the whole **Movie Maker** folder into the other photo folder, delete the
`project.json` inside the copy so it starts fresh, and double-click the launcher
there. (Or run `python3 movie_maker.py "/path/to/photos"` from Terminal using the
Movie Maker environment's Python.)

## Files

| File | What it is |
|---|---|
| `Start Movie Maker.command` | Double-click launcher; sets up Python on first run |
| `movie_maker.py` | The server and the movie renderer |
| `movie_maker.html` | The web page |
| `project.json` | Your saved choices for this folder |
| `../thumbs/` | Small preview images, created automatically |

## How it works (for the curious)

The page talks to a small Python web server running on your Mac. When you
press Create movie, the server builds every frame in Python — Pillow prepares
each photo and the text slides, OpenCV makes the pan, zoom and fades — and
pipes the frames into ffmpeg, which encodes the video. The work is split
across all your Mac's processor cores, the pieces are joined, and the music is
added at the end.
