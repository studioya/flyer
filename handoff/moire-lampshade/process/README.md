# Process visuals

Six files, each tied to a step in project.md.

- The SVGs are drawn from the real generator and G-code by a script, `make_process.py`, kept with the generator (not in this package).
- They follow the "Yarden Amir" design system: white ground, ink `#262422`, muted `#5F5A52`, IBM Plex Mono labels, and 45° hatching for sections.
- Colour appears only where it is the filament's own: red `#C8232C` and yellow `#F2C81E`, the colours the print files declare.
- The SVGs name IBM Plex Mono but don't embed it, so load it where they are placed. Otherwise the labels fall back to a system monospace.

| File | Step | What it is |
| --- | --- | --- |
| `01_pattern_two_gratings.svg` | 1. Draw from a seed | A 180 × 150mm patch of the unrolled shade (seed 1340). From left to right: the inner stripes, the outer ribs, and both overlaid, where the moiré appears. |
| `02_seat_section.svg` | 2. Fit the base | A section through one side of the seat: the FADO channel from my Rhino model, and the inner part's foot (45° cone, 1mm floor plate). It also shows the outer part standing on the rim, flush for 3.5mm, and the 0.4mm gap between the parts. |
| `03_gcode_layer_and_tool_change.gcode` | 3. Write the G-code | 30 lines from the four-arc test file. A layer starts in yellow with one stripe's three lines, each shorter than the last; later, the swap to clear PLA. |
| `04_rib_ends_rule.svg` | 4. Test and adjust | One layer of the outer part seen from above. Two real neighbouring ribs, with the first tests' 45° ends against the soft ramps, with each ramp's length and the no-overlap rule worked through. |
| `05_soft_ramp_rule.py` | 4. Test and adjust | The 18-line function that applies the no-overlap rule, from `lampshade_gen.py`. |
| `06_test_plate_layer.svg` | 5. Test colour | Layer 121 of the four-arc test plate from above, on the U1's 270 × 270mm bed: clear wall in ink, stripes in red and yellow. |
