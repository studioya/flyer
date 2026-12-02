# skin.py

Applies Yarden's surface layer to the v6 flyer and writes two test pages: `v8w/` (white ground) and `v9/` (v8w plus a drawn START panel). They run at job.yardenamir.com/v8w/ and /v9/, marked noindex. An earlier birch version, `v8b/`, is kept as it was but no longer rebuilt.

## Using it

    python3 tools/skin.py

It reads `v6/index.html` and overwrites `v8w/index.html` and `v9/index.html`. Rebuild v6 first if v6 changed.

## What it changes

- Section labels become tape labels: white Plex Mono 700 on an ink bar, tilted half a degree.
- Skill chips become hang tags: ink outline, square corners, a punched hole on the left.
- Hairline rows become one hand-ruled ink line at 50%.
- The mail button turns ink, with a 45° engraving hatch on hover.
- Oak text turns muted grey; the share link turns ink.
- On the laser bed, CUT and SHARE turn birch with a hatch hover; the START cap takes the laser's red.
- The story image's "Your turn" bar turns ink.

Layout, components, and copy stay exactly as in v6. The script asserts how many of each element it swapped, so a v6 change that breaks a match stops the build.

## v9 only

- The idle START panel is drawn rather than modelled: a white plate with an ink outline, ruler ticks along the top, registration corners, a READY readout with a blinking laser-red status dot, and an outlined START button that fills with a 45° hatch on hover.
- The dock slides up 1.2s after the page loads (a fade instead, with reduced motion).

## v10 (tools/make_v10.py)

Reads `v9/index.html` and writes `v10/`. Run `python3 tools/skin.py && python3 tools/make_v10.py`.

- The intro card is a machine warning label: "LASER CUTTERS ARE NOT A GAME." then, underlined in laser red, "This one is." and a PRESS PLAY bar. The panel button reads PLAY.
- Once the panel lands, a red laser line sweeps its ruler once.
- Pressing Share flashes the screen white, like a camera.
- The shared file is an MP4 (1080×1920, H.264, about 9s) of the laser cutting the piece and the pieces lifting out, encoded in the browser with WebCodecs and mp4-muxer@5.1.3. Browsers that can't encode H.264 get the PNG instead.

## v11 (tools/make_v11.py)

Reads `v10/index.html` and writes `v11/`. Run `python3 tools/skin.py && python3 tools/make_v10.py && python3 tools/make_v11.py`.

- No laser sweep; once the panel lands it jitters for half a second every 4.6s.
- The warning card ends at "LASER CUTTERS ARE NOT A GAME." and goes straight to PRESS PLAY.
- The video uses the flyer's own machine: rails slide in, the gantry drops from the top and bounces while the logo head homes with its LED blinking, the laser cuts with its glow and smoke, and the gantry runs off the bottom before the pieces lift. About 10s.

## v12 (tools/make_v12.py)

Reads `v11/index.html` and writes `v12/`. Run `python3 tools/skin.py && python3 tools/make_v10.py && python3 tools/make_v11.py && python3 tools/make_v12.py`.

- One shape at a time, no merging. Tapping another shape in the tray swaps the one on the sheet in place; tapping an empty spot moves the shape there.
- The warning's bar reads "... PRESS TO PLAY", without blinking.
- The video starts filming the moment Cut is pressed, while the laser animation runs (the encoder yields after every frame so the animation stays smooth).
- Share is live once the animation ends. If the video isn't done yet, tapping Share turns the button into a progress bar ("FILMING… 65%") and the video shares as soon as it's ready; if the phone refuses a share without a fresh tap, it says "Your video is ready · tap Share".
- The panel's first jitter comes about 4s after it lands, then every 4.6s.

## v12e and v12h (tools/make_v12_lang.py)

Reads `v12/index.html` and writes an English/Hebrew pair, each with a link to the other beside the logo.

- `v12e/`: v12 as it is, plus the "עברית" link.
- `v12h/`: everything in Hebrew and right to left: the flyer, the warning card, the panel and buttons, the status line, the share messages, and the video's text. David Libre for the serif and IBM Plex Sans Hebrew where the English uses Plex Mono, one size larger, with no letter-spacing. Year ranges are isolated so they read left to right.

The portfolio PDFs and the CV stay in English.

## v13, v13e, v13h (tools/make_v13.py)

Reads `v12/index.html` and writes `v13/`; then `python3 tools/make_v12_lang.py 13` writes the English/Hebrew pair. Same as v12, except Share stays greyed out while the video records, filling like a progress bar ("RECORDING… 40%", "מקליט… 40%"; right to left in Hebrew), and becomes the Share button once the video is ready, so a single tap always shares.

### No orphans (v13 on)

No page may end a text block with one word alone on its last line, or a tag list with one tag alone on its last row. `make_v13.py` adds `text-wrap: pretty` (headings `balance`), keeps role lines from breaking except at their "·" separators, and adds a short script that joins the last two words of every text block with a no-break space and, when a tag list leaves one tag alone, moves the nearest tag that fixes it to the end (again on resize). Check with:

    node tools/check_orphans.js v13e v13h

It loads each page at ten widths from 320 to 1440 and prints `ok` or each orphan it finds. The page server must be running (`python3 -m http.server 8765`).

## Live (tools/make_live.py, tools/make_og.py)

`python3 tools/make_live.py` publishes v13: `v13e` becomes `index.html` (job.yardenamir.com) and `v13h` becomes `he/index.html` (job.yardenamir.com/he). Both are indexable, link to each other, and share, copy, and print their own address (the Hebrew video and messages say job.yardenamir.com/he). The previous front page is kept at `v3/`.

`python3 tools/make_og.py` renders the link previews `og-en.png` and `og-he.png` (1200×630): white ground with grain, the mark, the headline and title line, "Cut up his resume →" / "תצרבו את קורות החיים שלו ←" with the address, and an egg-shaped piece cut out of the flyer page itself (the "Selected work" label, a project photo and titles, captured from the live page), lying on the card. `OG_SHAPE` and `OG_REGION` (work or tags) pick another cut.

## PDFs (tools/restyle_pdfs.py, tools/clean_backdrop.py, tools/desktop.py, tools/mobile.py)

The portfolio and CV PDFs are built from the Claude Design canvas pages. `restyle_pdfs.py <folder>` brings a copy of those pages in line with the design system v2 (white grounds, tape labels, grey instead of oak, ink links). `clean_backdrop.py [object|gentle] in.jpg out.jpg` turns a studio photo's near-white backdrop pure white: `object` for things that differ from the backdrop (tiles, terracotta), with dust specks removed; `gentle` for white porcelain and paper, which only lifts tones within a few shades of the backdrop. `caption_pdfs.py <folder>` sets object captions in `Title (year; materials)` form with the title in bold italic, and moves photo credits into the image corner. `desktop.py` and `mobile.py` export the A4 and phone PDFs (set `PDF_SRC` to the pages folder); both run `no-orphans.js` on every page. Check a PDF build with `node tools/check_orphans.js --widths=1123 file://…/name-desktop.html`.

## v14 (live)

`make_v14.py` copies v13 forward and changes three things, then `make_live.py` publishes v14e and v14h:

- The share image has no kicker line above the headline.
- While the machine is armed the page still scrolls. Only a touch that starts on a shape, a handle, or a free-drawn line holds the page still; a tap on empty sheet places the shape, a swipe scrolls. The page locks only while the laser runs.
- Shapes cannot be scaled below 150px across (`MIN_PX`); starting sizes are scaled up so none starts smaller.

`make_og.py` now sets the preview text larger (headline 100–108px, title 30–32px, call to action 50–54px, address 30px) so it reads at phone size.
- The gantry layer is fixed to the screen and drawn in screen coordinates, so it rides the scroll smoothly instead of being redrawn a frame behind.
