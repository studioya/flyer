# skin.py

Applies Yarden's surface layer to the v6 flyer and writes two test pages: `v8b/` (birch ground) and `v8w/` (white ground). Both run at job.yardenamir.com/v8b/ and /v8w/, marked noindex.

## Using it

    python3 tools/skin.py

It reads `v6/index.html` and overwrites `v8b/index.html` and `v8w/index.html`. Rebuild v6 first if v6 changed.

## What it changes

- Section labels become tape labels: white Plex Mono 700 on an ink bar, tilted half a degree.
- Skill chips become hang tags: ink outline, square corners, a punched hole on the left.
- Hairline rows become one hand-ruled ink line at 50%.
- The mail button turns ink, with a 45° engraving hatch on hover.
- Oak text turns muted grey; the share link turns ink.
- On the laser bed, CUT and SHARE turn birch with a hatch hover; the START cap takes the laser's red.
- The story image's "Your turn" bar turns ink.

Layout, components, and copy stay exactly as in v6. The script asserts how many of each element it swapped, so a v6 change that breaks a match stops the build.
