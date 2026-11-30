# Moiré Lampshade

- **Year:** 2026 (November)
- **Status:** prototype. Test pieces printed; the full shade not yet printed in its final materials.

## Materials and machines

- **Inner part:** clear PLA wall, with stripes in red PLA, yellow PLA, or both. Earlier test files used white PLA.
- **Outer part:** white ABS in the current test. Earlier test files used white PETG and white PLA.
- **Base:** IKEA FADO table lamp, 23cm version, with its spring clips.
- **Printer:** Snapmaker U1, four-toolhead tool changer, 0.4mm nozzles. Klipper firmware, Fluidd interface.
- **Software:** Python 3 with NumPy, which writes the G-code directly with no slicer. Rhino for the model of the base channel. U1 G-code Viewer, my own browser tool built on three.js, for checking files before printing.

## Dimensions

- **Shade:** ⌀140mm × 229.8mm above the base rim.
- **Inner part:** ⌀137.4mm × 230mm, of which 5mm sits in the base channel.
- **Walls:** inner 0.9–2.25mm; outer 0.9–2.0mm.
- **Gap between the parts:** 0.4mm.
- **Test arcs:** 90° segments of the real walls, 25mm, 30mm, 50mm, and 80mm tall.

## Credits

- **Collaborators:** none recorded. I wrote the generator in conversation with Claude, an AI model by Anthropic; whether to credit that is in open-questions.md.
- **Client or commission:** none; a personal project.
- **Photographs:** my own.

## Summary

A two-part 3D-printed lampshade whose stripes and ribs make a moiré that moves when you turn the outer part.

## Text

Two printed cylinders sit on an IKEA FADO lamp base, one inside the other. The inner one is clear PLA with coloured stripes on its inside face; the outer one has fine ribs on its outside. Turn the outer cylinder and the two sets of lines interfere, so a moiré moves through the light. I didn't model or slice anything. A Python script draws both patterns from one seed and writes every move as G-code for a four-head Snapmaker U1, swapping filament inside each layer. Each stripe and rib ends in a ramp whose length drifts slowly with height, so the edges soften instead of stepping. One rule keeps the ramps in order: two that face each other may meet at the skin, never overlap. Across the whole shade, it shortens 6% of the ramps inside and under 1% outside.

## Process

1. **Draw from a seed.** Two line gratings share one seeded warp: 64 lines at −23° inside, 59 at −31° outside, bent 8mm at a 60mm scale (seed 1340).
2. **Fit the base.** I modelled the FADO channel in Rhino. The foot follows it with a 45° cone and a 1mm floor plate, and the outer part stands flush with the base for its first 3.5mm.
3. **Write the G-code.** Python writes every move for the U1 at 0.25mm layers, with a head swap inside each layer of the inner part.
4. **Test and adjust.** The first 50mm test rings split at the foot and at the lid. So the foot got thicker, and the lid became 2mm with a 2.5mm fillet inside the corner. Stripes went 50% wider and ribs 50% thinner, and the rib ends became ramps of 0.8–2.8mm.
5. **Test colour.** Four 50mm arcs on one plate: red stripes; red and yellow alternating; a blended dither; and a dither that runs along each stripe. 200 layers and 397 head swaps.

## Key numbers

| Setting | Value |
| --- | --- |
| Seed | 1340 |
| Inner stripes | 64 lines at −23°, 57% stripe |
| Outer ribs | 59 lines at −31°, 41% open |
| Shared warp | 8mm at 60mm scale |
| Nozzle; layer height | 0.4mm; 0.25mm |
| Line width | 0.45mm (outer ribs 0.375mm) |
| Inner wall | 2 clear lines + up to 3 stripe lines |
| Outer wall | 2 skin lines + up to 3 rib lines |
| Gap between the parts | 0.4mm |
| Rib and stripe ramps | 0.8–2.8mm, drifting over about 22mm |
| Ramps shortened by the no-overlap rule | inner stripes 6.2% of gaps (shortest to 81%); outer ribs 0.6% (shortest to 91%) |
| Largest ramp change between layers | 0.1mm |
| Nozzle temperature | PLA 225°C; ABS 260°C |
| Bed temperature | PLA 60°C; ABS 90°C |
| Four-arc test plate | 200 layers, 397 head swaps; 3h 54m by the viewer's estimate, 8h 23m by the generator's |
| Head clearance checked on two-object plates | 72.5mm |
| Generator versions kept | 15 |
