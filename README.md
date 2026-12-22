# Overnite website

One-page site for Overnite: https://overnite-records.vercel.app

Plain static HTML, no build step. Everything (text, styles, script) is in `index.html`.

## Edit

- Several people (and their AI tools) edit this file. Run `git pull` right before you change anything and edit the pulled file, never an older copy: writing back an old copy silently undoes everyone else's changes (this happened twice to the scroll hover fix, see Cursor below).
- Text: search for the sentence in `index.html` and change it.
- `assets/edits/`, `assets/reel/`, `assets/morph/`, `assets/wall/`, `assets/glitch/` and the Anton, Archivo and Montserrat fonts belong to the page before 22 December 2026 and to `preview/`. The main page no longer uses them. Delete them together with `preview/`.
- Hero text: "Viral Overnite." with the motto "Blew up overnite." under it (from the Label Motto page in Notion).
- Browser tab and Google icon: the moon logo on a dark rounded square. `favicon.svg` is the master; `favicon.ico` (16/32/48), `favicon-96.png`, `icon-192.png` and `apple-touch-icon.png` (180) are made from it. If the logo changes, redraw `favicon.svg` and re-export those. Google only shows a new icon after it crawls the site again, which can take days to a few weeks.
- Link preview (`share.jpg`, 1200x630): the hero without the clips, so no people or edits are in it. Remake it when the hero text or logo changes.
- Top bar wordmark: the hand-drawn OVERNITE™ lettering next to the moon, inline in `index.html` (`.logo__type`, 34px tall). OVER and ™ take the text colour, NITE and its star `--accent-hi`. The original file is `assets/logo/overnite-lettering.svg`; if it changes, copy its paths into the two groups again.
- Logo and mascot: a full cream moon with a black orb in front of its right side, which makes the crescent. The orb has blue cat eyes. Everything is drawn in code, with no image files. It only appears in three places: the top bar logo (static, only the pupils move), the hero (top right) and the blue band at the end. The shared colours live in the hidden `<svg>` with the `mn-` ids right after `<body>`. Script part 8 draws the orb's face and moves it.
  - The face is flat, but every point of the eyes and grin is wrapped around a ball and turned toward the mouse. When it looks to one side, the far eye and that end of the grin squeeze toward the edge and slide out of sight.
  - The grin is modelled on the reference video: it starts as a thin slash drawn in from the right, then opens into a wide grin up to eye level with two rows of rounded interlocking teeth, and the eyes lift. When the mouth closes, it disappears at once.
  - On desktop the orb in the hero hunts (the one on the blue band only follows you with its eyes). When the mouse comes within about one orb width, it leaves the moon (the full moon stays behind), grins and follows the cursor on a soft spring, slower than the mouse. If the mouse gets far away, it floats home. If it catches the cursor, the jaw drops, it snaps shut and the cursor is gone for 3 seconds. Then it chews, floats home looking pleased, and rests for a moment.
  - The orb is always in front of the moon and moves freely, including straight over it (no invisible blockers). It is a little smaller than the moon, so right over the middle it swells just enough (up to about 20%) to cover it, so you never see a white ring around it. When you come close, it pounces straight at the cursor (about half a second), then follows at the slower speed.
  - It blinks now and then. On touch screens, and with reduced motion, there is no chase, only the eyes and the head turn.
- Edits: 50 clips (`assets/clips/cNN`, 5 seconds, 540px tall, H.264 and a still) feed the hero ring and the results wall through the `CLIPS` list in the script (name, width / height). They are accepted posts on our own campaigns from the approved editors in the Clipster Music Editor Bank: movies, series and cartoons only, no sports, highest engagement first, never the same editor twice in a row. Which clip is which post stays off the site (Kon's Mac, `Code and Websites/notes/overnite-clips`, with the scripts that cut them). Do not put editor, song or artist names on the page.
- Speed: Chrome and Edge slow the whole page down to the speed of the videos (30 frames a second, mouse and scrolling too) as soon as two `<video>` elements are visible. So in those browsers the videos stay off the page and are drawn onto canvases (`skin`, script part 1). Never put two `<video>` elements on the page. Only H.264: many laptops have no chip for AV1 and it kept a processor core busy. The `.av1.mp4` files are no longer used. No `data-lens` on a big sheet, it made the results section several times heavier.
- Hero ring (`.ring`, script part 3a): the clips hang on the inside of a big cylinder. The line runs through all 50 before one comes back, only the few near the screen are loaded and playing, the others give their memory back. It turns by itself, visitors can throw it. The script sizes the clips so the biggest one stays below the button.
- Numbers: plain text. Any element with `data-roll` rolls its digits into place once. The big "150B" (`.mega`, script part 3c) is filled with ONE video, `mosaic.mp4`, that holds about 260 edits in their real shapes (`mosaic-s` with 66 for phones). A black sheet with white digits lies over it, blend mode "multiply". So it costs one small video, not 260.
- Campaign results (`#results`): a sheet of glass over a wall of edits that slides while you scroll. The sheet is centred in the space under the top bar and shrinks with the window height, so the two never touch. The wall takes its clips from `CLIPS` (script part 3b). In Chrome and Edge the whole wall is ONE film (`wall.mp4`, phones `wall-s.mp4`), every tile shows its piece of it on a canvas, and the blur behind the sheet is drawn once from the stills. In Safari the film ran at 8 frames a second and separate videos at 60, so Safari and Firefox play separate videos (14 at most, 6 on phones). Test both engines after every change here.
- Why Overnite (`#campaign`): four cards. In all small texts the key words are `<b>` (white), the rest is grey.
- What we sign (`#artists`): three lines.
- References and demo form (`#send`): the playlist stands next to the form, so artists hear what fits and send theirs. It is set like a playlist in Spotify (`.pl`, script part 7). A click anywhere on a song plays or pauses it in Spotify's own player (official iframe API, loads when someone first touches the playlist): whole songs for visitors signed in to Spotify, previews for the others. The green icon opens the song on Spotify. It is exactly as tall as the form, the songs scroll inside. The list is a copy of the Spotify playlist "Overnite References": after changing the playlist run `python3 tools/update-playlist.py`.
- How it works: three cards, words on top, a small scene below (playing track, contract being signed, the track as a sound page full of edits, `assets/clips/sNN.jpg`).
- Page end order: Questions (same list and motion as the Clipster VSL page, script part 10), the blue "We are ready. Are you?" panel, references and demo form, then the hand-drawn Overnite lettering across the whole screen as raised glass (`.mark`, script part 9; the light sweep is masked by `assets/logo/overnite-mark.svg`).
- Cursor: on desktop the mouse is a small dot that inverts what is under it and stretches with movement (script part 4). It is two stacked dots with blend modes (`saturation` takes the colour out, `difference` inverts), and over blue surfaces (the closing band, buttons, pills, a hovered genre) it is plain black. The list of blue surfaces is `BLUE` in part 4. What is under the mouse comes from part 4a, which also re-checks while scrolling, so the cursor and every hover look follow the page when you scroll without moving the mouse. That is why the CSS uses the `.is-hot` class instead of `:hover`: don't write new `:hover` rules, add the element to `HOT` in part 4a and style `.is-hot`.
- Glass: `.glass` is only used where something moves behind it (top bar, results sheet). On the top bar Chrome bends the picture at the rim (`data-lens` = rim width in px, script part 2). The results sheet and other browsers get a plain frost. Keep it to one or two on screen.
- Numbers as of December 2026, given by Kon: 150B views, 4,000+ campaigns, 650K+ accounts. The others are from November 2026 (Metabase, Chartex). Update them when they move.
- Colours: the `:root` block at the top of the `<style>` tag. Black and neutral greys, the moon cream is the main button, the blue belongs to the mascot's eyes, the logo and the closing panel.

- Fonts: big text is Inter (self-hosted, `assets/fonts/inter-latin-var.woff2`), like the Clipster VSL page. Small text is the system font, which on every Mac and iPhone is Apple's SF Pro, with apple.com's settings (17px, 600, -0.022em). Other devices show Inter there too.
- Spacing: `--sec` is the space between sections, `--head` the space under a section heading, `--air` the space around the hero button. Change the variable, not single sections. The ring sizes its clips so the biggest one stays below the button.

Preview locally with `python3 tools/preview.py` and open http://127.0.0.1:4321.

## The wall film

After changing `CLIPS`, make the film again, or the tiles show the wrong edits: `python3 make-wall.py <this folder>` (Kon's Mac, `Code and Websites/notes/overnite-clips`). It uses the same order and sizes as script part 3b.

## Making new edit clips

```
ffmpeg -ss 8 -t 5 -i input.mp4 -an -vf "scale=-2:540:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset slow -crf 26 -movflags +faststart assets/clips/c51.mp4
ffmpeg -i assets/clips/c51.mp4 -frames:v 1 -q:v 5 assets/clips/c51.jpg
```

Then add `['c51', width / height]` to `CLIPS`. Cut off black bars first (`crop=W:H:X:Y` before `scale`, values from `cropdetect`) and start at a bright moment. With reduced motion or Save-Data turned on, visitors see the stills only.

## Keeping it smooth

- All moving parts share one frame loop (`ticker` at the top of the script). It only runs while something moves and stops by itself.
- Nothing inside the loop reads layout: section positions are measured on load, resize and font load, and the scroll position comes from the scroll listener.
- The ring and the wall stop completely when they are off screen or the tab is hidden.
- `backdrop-filter` over video is expensive: only the results sheet does it. Don't move `<video>` elements directly every frame: move a wrapper.

## Open items

- Demo form: picking "Something else" as genre opens a "Which genre?" field. Track links and TikTok links are lists of boxes: once a box has something in it, a new empty one appears below (up to 10). Every file pick adds to the list (no replacing), each file can be removed with its ×, and the button then reads "Add another file". All of it is script part 5. `data-endpoint` on the form is `https://rev.clipster.com/api/overnite/demo` (live since Dec 22): each demo lands in Revenue OS, screen Overnite, Demos. Keep three things when you edit the page: that address, the line `<script src="assets/demo-send.js"></script>` above the main script, and the `sendDemo(...)` call in script part 5. Files go up in pieces with progress, at most 50 MB each. A new form field also needs a change in Revenue OS, or it is dropped (see `notes/overnite-demo-endpoint.md`). The form has no `mailto:` action on purpose: Chrome marks that as not secure and turns autofill off.
- The form also asks "Is it out already?" (required), a Spotify artist link and a free note (both optional). Planned: the form sends straight into Revenue OS, where every demo can be played.

## Preview pages

`/preview/a`, `/preview/b` and `/preview/c` are snapshot copies of `index.html` (23 November 2026) for trying out the glitch background from the V1 brand board (page 1 of "Overnite V1 Preview.pdf"). They are not linked anywhere and tell search engines not to index them. They do not follow later changes to `index.html`.

- A: the glitch picture (`assets/glitch/glitch.webp`) behind the hero instead of the edit clips.
- B: the glitch picture with the edit clips faintly on top.
- C: the hero look for the whole page. One fixed glitch picture (`.gx-bg`, the hero's picture) sits behind everything: it drifts, tears now and then, has scanlines, and darkens a little once you scroll past the hero (scroll-driven). No section has its own picture or hard edge; the clip wall, the blue band and the form fade in and out. Big headings have a red/cyan split; the moon and the orb have red/cyan edges, scanlines and occasional tears. Only transform and opacity animate, no filters.

Delete the `preview` folder (and `assets/glitch` if no variant is kept) once a decision is made.

## Deploy

Hosted on Vercel (project `overnite-records`). Every push to `main` goes live automatically within about a minute. Other branches get their own preview URL.
