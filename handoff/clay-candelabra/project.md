# Clay Candelabra (working title)

- **Year:** 2026 (printed and tuned 10–15 November 2026)
- **Status:** prototype (complete greenware prints at 110% and 130%; firing not confirmed, see open-questions.md)
- **Slug:** clay-candelabra

## Materials and machines

- **Clay:** workshop clay body, name not recorded (see open-questions.md)
- **Printer:** 3D Potterbot 10 XL clay printer, ram (piston) extruder, 2mm nozzle, Duet controller running RepRapFirmware 3
- **Software:** Python 3 (trimesh, shapely, networkx, scipy, NumPy) for my own slicer and G-code generator; Ultimaker Cura for the first attempt only
- **Model:** candelabra STL, nine tubes in one shell (origin of the model not recorded here, see open-questions.md)

## Dimensions

- 130% version (v9, v10), as sliced: 133 × 135 × 182mm, 101 layers of 1.8mm
- 110% version (v8), as sliced: 112 × 115 × 154mm, 86 layers
- Candle holes: 10.6mm × 12.6mm deep
- Wet sizes; fired size not measured

## Credits

- Design, slicer, and printing: Yarden Amir
- Collaborators: to confirm (see open-questions.md)
- Client or commission: none recorded
- Photographs: phone photos taken in the Bezalel workshop; photographer to confirm

## One-line summary

A nine-branch clay candelabra, 3D printed in clay from G-code I generated myself instead of a slicer's.

## Body text

This is a clay candelabra with nine branching tubes, printed on our workshop's 3D Potterbot 10 XL from G-code I wrote myself. Cura kept leaving strings and blobs, because a ram pushes clay that compresses and answers late. So I wrote a small slicer in Python. It finds each tube in every slice, props the crotches with hidden corbels that step out 1.5mm per layer, and draws each layer as one continuous line, so the nozzle rarely has to stop. When it does stop, it pulls the clay back while still moving along the wall, and pushes it out again while already moving on. Six short test prints set the numbers. The retraction, for example, is 2500 units, halfway between the two best of four tested values: 1500, 2000, 3000, and 4000.

## Process

1. **Failure in Cura.** The model sliced in Cura printed with strings and blobs between the tubes: the ram pushed its prime out while standing still.
2. **Calibration prints.** A flow cylinder (100mm across) set the base flow at 90%; a 5 × 5 first-layer matrix (Z1.5–3.5mm × 90–150% clay) set the first layer at Z3.5mm; four pairs of cylinders tested retraction at 1500, 2000, 3000, and 4000 units.
3. **Support from the model itself.** The slicer tracks each tube through the layers by fitting circles, stands a clay cylinder under it up to where it splits, and adds hidden corbels under any wall overhanging more than 2.6mm, stepping 1.5mm per layer. A 12mm rib grid came first and was dropped.
4. **One line per layer.** Each island is routed as one continuous path (inner wall, cylinders, corbels, then outer wall). Retraction happens over a 10mm wipe along the wall, with a 2mm lift and a prime spread over the next 15mm.
5. **Full prints.** v8 at 110% was the first complete print (86 layers, about 65 min). v9 went to 130%, with thin tubes widened to 20.6mm, double walls, fuzzy skin of ±0.7mm, and floored, vented candle holes.
6. **Flow at 1.8mm layers.** A double-wall ring printed in bands of 100, 92, 85, and 78% flow: 100% squashed, 78% delaminated. v10 uses 88%.

## Key numbers

| Setting | Value |
| --- | --- |
| Line width / layer height | 2.5mm / 1.8mm |
| First layer | Z3.5mm, 1.40 E units per mm |
| Later layers | 1.48 E units per mm (88% of the first flow-test value) |
| Retraction | 2500 E units over a 10mm wipe; 50% for hops under 20mm, 80% under 60mm |
| Prime | same amount, spread over the first 15mm of the next path |
| Travel lift | 2mm |
| Speeds | 15mm/s first layer, 25mm/s walls, 100mm/s travel; minimum 20s per layer |
| Corbels (v10) | 105 pieces, 1007mm of path |
| Fuzzy skin | ±0.7mm every 2mm, outer wall from layer 4 |
| Print time (v10) | about 93 min plus start, 301 travels, 99.8m of path |

| Iteration | What changed |
| --- | --- |
| Cura | strings and blobs; starting point |
| v1–v7 (11 Nov) | own slicer: single then double wall, support cylinders, corbels, one-path routing |
| v8 (12 Nov) | first complete print, 110% |
| v9 (15 Nov) | 130%, double walls, wider thin tubes, fuzzy skin, candle-hole floors and vents |
| v10 (15 Nov) | flow down to 88% after the flow-band test |

E units follow Cura's convention for 1.75mm filament (1 unit = 2.405mm³ of clay as the slicer counts it).
