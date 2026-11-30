# PDF composer (experiment)

Composes A4-landscape portfolio boards from a project spec. Not wired into the flyer, the canvas, or the published PDFs.

## Using it

    python3 compose.py example/lasers-ceramics.json out/

Writes `out/<slug>.html`, `out/<slug>.pdf`, and one PNG per page. Image paths in the example point at a local cache; use your own.

## What it does

For each page it tries several arrangements (text beside the plates on either side, text above them, a matrix) and keeps the best-scoring one. The score rewards how much of the page the work gets and even row heights, and penalises plates under 150px tall.

- Never crops the work: photos keep their proportions; rows are justified to fill the width exactly.
- A test series is set as a matrix: equal cells, labelled at the axes (`"matrix": {"rows": [...], "cols": [...]}`).
- Surface from the yarden-design skill: tape labels, `Title (year; materials)` captions with the title in bold italic, photo credits in the image corner, no orphans (`no-orphans.js`), and a machine folio ("sheet 02 of 10").

## The spec

`{"slug", "running", "pages": [{"label", "title", "body"?, "rows"?, "notes"?, "matrix"?, "caption"?, "cover"?, "toc"?, "images": [{"src", "alt", "credit"?, "caption"?: {"title", "year", "materials", "note"?}}]}]}`
