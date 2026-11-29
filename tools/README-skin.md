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
