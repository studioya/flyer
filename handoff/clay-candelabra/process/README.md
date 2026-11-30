# Process visuals

Steps refer to the numbered process in `../project.md`. The drawings were made from the real G-code files, not redrawn.

| File | Step | What it is |
| --- | --- | --- |
| `01_first_layer_matrix.svg` | 2 | Toolpath of the 5 × 5 first-layer test: spiral pads, rows at Z1.5–3.5mm, columns at 90–150% clay. The tail at bottom left marks the lowest height and lowest clay. Drawn from `first_layer_matrix.gcode` |
| `02_section_Y280.svg` | 3 | Vertical section through the centre of `candelabra_v10.gcode` (Y280), one dot per bead: support cylinders (open beads) under the tubes, hatched corbels at the crotches, candle-hole floors, plugs, and sockets near the top |
| `03_layer30_toolpath.svg` | 3, 4 | Layer 30 of `candelabra_v10.gcode` seen from above: double outer wall with fuzzy skin, support cylinders, corbels, and the short joining pieces that make each island one continuous line |
| `04_retraction_code.py` | 4 | 28-line excerpt of my slicer: hop-scaled retraction (50 / 80 / 100%) and the retract-while-wiping routine |
| `05_gcode_fragment.gcode` | 4 | 26 lines of `candelabra_v10.gcode`, layer 40: end of a wall, a 2000-unit retract spread over a 10mm wipe, a 2mm lift and travel, then the next path starting with its prime added to the first moves |

The SVGs follow the yarden-design skin: ink #262422 on white, with labels in IBM Plex Mono. Path types are told apart by how they're drawn, not by colour: walls are solid ink, support cylinders are thin lines or open beads, corbels carry the 45° test-plate hatch, and joining paths are dashed. Floors, plugs, and hole floors are clay brown (#8a6a4a), the only colour, taken from the material. The base line in the section is hand-ruled. Paper grain and tape labels belong to the page layout, so they're not in these files.
