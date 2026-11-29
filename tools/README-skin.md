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
