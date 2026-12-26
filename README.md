---
type: Index
title: "3D Printing · A1 workshop and Third Shadow"
description: "A1 reference library, filament and project guides, shared printer setup and a rotating prime sculpture."
tier: reference
owner: shared
sensitivity: public-ok
tags: [3d-printing, pla, bambu-lab, mathematical-art, reference, filament]
timestamp: "2026-12-26T19:33:54Z"
path: 3D_printing/README.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/README.md"
---
# Bambu Lab A1 workshop

**[Open the reference library](reference/README.md)** · [Filament primer](reference/filaments.md) · [Projects by material](reference/projects.md) · [Share one printer](reference/sharing.md) · [Table stability and calibration](reference/stability.md)

**[Connect the A1 on Linux Mint Cinnamon](printer/linux-mint.md)** · Install Bambu Studio, connect to the printer and check the AMS Lite.

**[Set up the A1 status monitor in Codex on Windows](printer/README.md)** · Copy the first prompt into Codex on the printer PC. Bambu Studio can print the projects without MCP.

For contributors, [agent instructions](AGENTS.md) cover print checks and ambitious prompting. The [local OKF profile](reference/okf-profile.md) includes a reusable YAML example.

## Third Shadow

**Turn the tower until its pointer meets 71. Look straight down through the white rim.**

<img src="third-shadow/images/third-shadow.jpg" alt="Ray-traced model of the sky-blue seven-lobed tower on its black prime dial, with a white crown and an apricot band." width="580">

A desktop sculpture in four colors. Each of 46 paths winds up the outside and back down the inside. Pick any two and they link once. At the bottom, two patterns of plastic let a number appear and disappear as you turn the tower by hand.

[**Explore the math and the hidden details**](third-shadow/FIELD-GUIDE.md) · [Bambu Studio projects](third-shadow/A1/) · [STLs in millimeters](third-shadow/print/) · [Parametric source](third-shadow/build.py)

**[Try the four-prime prototype](four-primes/README.md)** · Turn a standalone dial to reveal 17, 71, 127 and 181. An interactive preview shows the mechanism before you print.

## Print the puzzle first

Download each linked file with GitHub's **Download raw file** button. Open the 3MF **as a project** in Bambu Studio to keep its filament changes. These projects contain editable models and settings. Slice locally before printing.

| Order | Project | Filament in the model | Studio estimate |
|---|---|---|---|
| 1 | [00a · Key](third-shadow/A1/00a-key.3mf) | Black, then white | 27 min · 9.1 g |
| 2 | [00b · Window](third-shadow/A1/00b-window.3mf) | Black | 20 min · 3.6 g |
| 3 | [01 · First Light](third-shadow/A1/01-first-light.3mf) | Apricot | 1 h 39 min · 10.1 g |
| 4 | [03 · Dial](third-shadow/A1/03-dial.3mf) | Black, white, Apricot | 1 h 58 min · 65.7 g |
| 5 | [02 · Orbit](third-shadow/A1/02-orbit.3mf) | All four colors | 20 h 42 min · 233.7 g |

**00a + 00b** make the entire pocket puzzle. Set the perforated disc inside the key, flat face down and small rib up. Turn the small rib toward the white tab. Use bright light from above. Try sliding it gently within the rim if the image is faint.

**01** is a separate 68.8 mm sculpture. Check the open windows between the ribs, the short bridges and the upper lip. Stop here if the strands sag or the nozzle hits them. Resolve those issues on the small part before starting the long print.

**02 + 03** make the entire full-size sculpture. Lower Orbit into the circular recess of the dial, perforated face down. The design uses a gravity fit. Leave the parts unglued so the tower can turn. The fit allows 0.45 mm of play per side. Hold the base still and turn the white foot gently. The diamond-shaped point above the rim is the index. The tower lifts straight out, so carry the two pieces separately. Assembled size is **168 mm across × 214.4 mm tall**.

<img src="third-shadow/images/first-light.jpg" width="290" alt="Apricot First Light test sculpture"><img src="third-shadow/images/dial.jpg" width="440" alt="Close view of the pointer at 71 and the different tick lengths">

## Check the printer and spools

- The projects target the [Bambu Lab A1 Combo](https://cdn1.bambulab.com/documentation/quick-start-f507128172bdf/Quick%20start%20guide%20-%20A1%20combo-EN.pdf#page=30), stock 0.4 mm nozzle, Textured PEI Plate, 0.20 mm Standard, 2 walls, 15% infill, supports off, no brim. Keep the supplied upright orientations and the tower's prime tower position.
- I used **Bambu PLA Pure** for the estimates. Black and Apricot match the box labels. Verify the white and sky-blue materials on their spools. Change any differing profiles in Studio, map each color to the actual AMS lite slot, recalculate flushing volumes if needed and slice again. The colors below refer to project filaments. You can map them to any matching AMS slots.
- In Preview, choose **Filament** and check the transitions, plate bounds, prime tower and bridge paths. The two long parts together use about **299 g** in the test slice. Allow extra for setup and retries.
- If the layer changes disappear when importing the 3MF, use the STL at 100% and add the changes below. The layer number is the **first** layer of the new color. Use 0.20 mm throughout, including the first layer.

| Part | Layer 1 | Later color changes |
|---|---|---|
| Key | Black | 9 white |
| Window | Black | None |
| First Light | Apricot | None |
| Orbit | Black | 7 white · 34 sky blue · 525 Apricot · 537 sky blue · 1,028 white |
| Dial | Black | 21 white · 25 Apricot |

## What has been tested

All pictures are renders of the STL geometry. **No physical print has been tested yet.** Bambu Studio 02.09.02.65 sliced each saved A1 project locally with no reported slice warnings. Those estimates include the modeled color changes. No print was sent. No sliced G-code is committed. A separate section check found that every connected island at each 0.20 mm layer overlapped the preceding layer, except the first layer on the bed. That test cannot predict adhesion, stringing, vibration or bridge quality.

## Make a variation together

From the repository root on Linux or macOS, using Python 3.12, run the following commands.

```sh
cd third-shadow
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py
.venv/bin/python verify.py
```

Build one design with `build.py trial`, `mini`, `dial` or `full`. The generator rewrites the corresponding STLs. **The 3MF projects are a separate snapshot.** When changing geometry, replace the model in the matching Studio project, check the layer schedule against the new heights, save it and slice again. The verifier checks the snapshot's triangle counts, so a changed mesh may trigger a reminder to update the project. Run `verify.py --layers` for the slower per-layer check.

Before editing, pull the latest work and create a branch for the experiment. Keep a successful model together with its generator, profile notes and a photo if you choose to share one. This repository is public.
