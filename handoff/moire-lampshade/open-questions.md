# Open questions

These aren't settled in what we did, so the pages shouldn't guess them.

## Name and status

- **Title.** I used "Moiré Lampshade". In our sessions you called it "the lampshade", "the parametric lampshade", and "the moiré" one. Is there a name you want?
- **Status.** I wrote "prototype": the 50mm test rings were printed, but I don't know which of the later test files you printed. The later files are the 25mm, 30mm, 50mm, and 80mm arcs, the four-arc plate, and the ABS outer arc. Has the full-size shade been printed in any version?
- **Final materials.** These are still open: red, yellow, or both for the stripes, and white ABS, PLA, or PETG for the outer part. The pages say "tested" for now.
- **Year.** The first files are from 3 November 2026 and the last tests from 16 November 2026. "2026" should be safe unless the project started earlier.

## Images

- **There are no photos of printed pieces.** The only photo is the FADO base. Photos of the test rings, the arcs, or the finished shade, lit and unlit, would make a far better hero than a viewer screenshot. A pack shot of the printed arcs on white would also fit the white ground.
- **Photographer of the base photo** (`02_fado_base_with_spring_clips.jpg`). I've assumed it's yours. It has no camera data.
- **Generated previews left out.** I left out the simulated images we made: the lamp lit from inside, the wall-light preview, and the backlit arc renders. They predict how it might look, so they count as generated. Tell me if you want any of them back, labelled as renders.
- **The full-size shade in the viewer.** It looked poor in a screenshot: the fine layers alias into false ripples. A real photo would be better.

## Names and brands

- **Filament brands and exact product names** for the clear, red, yellow, and white PLA, the white PETG, and the white ABS. I only know the colours and types.
- **IKEA FADO.** You called it "the 23cm version". I've written that, but please check it's the name IKEA uses for that size.
- **Crediting AI.** The generator and checks were written with Claude (Anthropic) in conversation. Do you want that in the credits, and how should it be worded?

## Numbers worth checking

- **Ramp statistics.** In our session I said the no-overlap rule shortens about 1% of ramps. That figure came from a sketch of the rule, not the final code. Run on the real generator over the whole shade, it is 6.2% of gaps for the inner stripes (shortest to 81%) and 0.6% for the outer ribs (shortest to 91%). project.md uses the corrected figures.
- **Print times are estimates.** For the four-arc plate (50mm), the generator says 8h 23m and the viewer 3h 54m. If you printed it, the real time is better than either.
- **The spring clips.** You bent them to sit on the inner part's 1mm floor plate. The seat drawing doesn't show the wire, because I don't have its exact position or gauge.
- **Base dimensions.** The 23cm figure is IKEA's. The channel dimensions in the section drawing come from your Rhino model (`base_channel.3dm`).
