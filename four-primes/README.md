---
type: Workflow
title: "The Oracle · Four-prime prototype"
description: "Print a two-piece optical dial or try its four alignments offline."
tier: reference
owner: shared
sensitivity: public-ok
tags: [3d-printing, primes, optical-puzzle, bambu-lab]
timestamp: "2026-12-26T02:05:00Z"
path: 3D_printing/four-primes/README.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/four-primes/README.md"
---
# The Oracle · Four primes

Hold the Apricot center ring still and turn the outer rim. Each time a white diamond passes the pointer, a number appears through the 55 holes. Try guessing the next one from the length of the turn.

[Download the interactive preview](https://github.com/benbulloch79/3D_printing/raw/refs/heads/main/four-primes/preview.html) and open the saved HTML file in a browser. It runs offline. **Play** tours the four positions. Drag the rim, use the slider for fine adjustments or choose a prime. **Lift the mask** exposes all 220 dots while the magnified window keeps showing the covered view.

<img src="oracle-127.jpg" width="660" alt="Render of the two printed parts aligned to show 127. A black circular face with 17 blue petals, a raised Apricot grip and pointer, and four diamonds among the white ticks.">

The picture is a ray-traced render of the STLs. The preview calculates the overlap of the printed circles from directly above, with ideal contrast. It omits shadows, filament texture, alignment play and the effect of looking through the holes at an angle.

## Print the prototype

This is a standalone 112.4 mm dial, 9 mm tall when assembled. It tests the four-number mechanism separately from the [original 71 tower](../README.md). The two designs have different interfaces.

| Download the Bambu Studio project | Layer changes at 0.20 mm | Estimated time and PLA |
|---|---|---|
| [01 · Key, lower disc](A1/01-key.3mf) | Start black. Switch to white on layer 9. | 51 min · 23.5 g |
| [02 · Face, upper mask](A1/02-face.3mf) | Start black. Switch to sky blue on layer 10 and Apricot on layer 13. | 50 min · 18.0 g |

1. Download the two raw 3MF files. Open each **as a project** in Bambu Studio. Both use the A1 with a 0.4 mm nozzle, Textured PEI Plate, 0.20 mm Standard, 15% infill, two walls, supports off and no brim. The [plain STLs](print/) use millimeters.
2. Verify each spool's material and map its color to the correct AMS lite slot. Estimates use Bambu PLA Pure for all colors. Recalculate flushing after any material changes. Slice locally. Check that the bottom dots print white, the holes stay open and the prime tower is clear. The earlier project's layer schedule does not apply here.
3. Leave both parts at 100% and print flat in the supplied orientations. Check the underside of the face for strings or a flared edge. Set it inside the key with the blue petals up. The two parts lift apart without fasteners.
4. Keep the pointer nearest you. Under bright overhead light, look straight down and turn the rim **counterclockwise** to see 71 → 127 → 181 → 17 → 71. Adjust sideways gently if the image is faint. The design allows 0.35 mm radial play and 0.4 mm above the white dots. Turn slowly near each diamond. The positions have visual markers, with no mechanical detents.

**Test status.** Both saved projects sliced without warnings in Bambu Studio 02.09.02.65. The estimates include the filament changes. The prototype has not been physically printed. First check that the discs turn freely and that dark cells stay dark when centered. A side light can leave even correctly positioned dots in shadow.

## How the reveal works

The outer disc keeps the original 198 equally spaced positions for 2 through 199. Four diamonds replace four of the 46 long prime marks. A prime at position *p* sits (p − 71) × 360° / 198 clockwise from the starting diamond. The uneven spacing of those four primes sets the intervals between the reveals.

- **17** is the seventh prime. Count the 17 petals on the face.
- **71** reverses 17 and recalls the eclipse in the original artwork.
- **127** is the Mersenne prime 2⁷ − 1.
- **181** reads the same in either direction.

Each number occupies a five-row, eleven-column patch. Every cell gets a white dot. To turn a pixel off, the generator moves its dot half a pitch along both axes, under the solid material between four holes. At an alignment the visible dots form the number. In between, pieces of dots cross the aperture edges. The preview draws those intersections continuously, using the same coordinates as the model.

## Change the design

Use the Python 3.12 environment in the [main instructions](../README.md#make-a-variation-together). From this directory run `python build.py` to regenerate both STLs and refresh the geometry in [preview.html](preview.html). The A1 projects are saved snapshots. If geometry changes, replace the models in Studio, check their layer changes, reslice and save them before running `python verify.py`.

The verifier compares the preview layout with the generator, checks the print meshes and layer starts, and reads all 55 cells from the STL sections at all four alignments. It searches all 198 integer ticks for duplicate readings at a 1 mm² brightness threshold and tests for collisions every 15°. It does not predict printer tolerances or visibility under real lighting.
