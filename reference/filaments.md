---
type: Domain Narrative
title: "Filament primer for the A1 and AMS Lite"
description: "Compare PLA, PETG, TPU, soluble supports and engineering filaments, then check the spool, feeder, profile and plate."
tier: reference
owner: shared
sensitivity: public-ok
tags: [3d-printing, filament, pla, petg, tpu, a1, ams-lite]
timestamp: "2026-12-26T19:35:45Z"
path: 3D_printing/reference/filaments.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/reference/filaments.md"
---

# Which filament should we use?

**Start with the PLA you already own.** The first roll I'd buy for a different capability is **plain PETG** for clips and things that get wet. Buy **TPU 95A** when you have a specific soft part in mind. For the prime puzzles, stick with opaque PLA.

Choose for how the part will behave. Should it hold its shape, flex a little or squash and spring back? Will it see sun, warmth or moisture? Can the printer **and** its feeder handle the exact roll?

## Read the label first

The pictured boxes identify **Bambu PLA Pure Absolute Black** and **Bambu PLA Pure Apricot** (the yellow-orange roll). Check the actual labels on **white** and **sky blue** before assigning their profiles. Color tells you very little about the plastic. A refill needs a compatible reusable spool before it goes on the feeder.

- The full-size A1 takes **1.75 mm filament**. Its stock nozzle opening is **0.4 mm**. These numbers describe two different things. Match the installed nozzle and plate in Studio. [A1 specifications](https://cdn1.bambulab.com/documentation/quick-start-b5f1a684f77/A1%20Combo%20Quick%20Start_V0%28EN%29.pdf#page=30)
- Read the complete name. **PLA Pure**, **PLA Basic**, **PLA Silk** and **PLA-CF** have different formulations. **HF** means high flow in Bambu's PETG HF. **CF** and **GF** indicate carbon or glass fibers. A suffix can change the nozzle and feeder requirements. [Bambu filament comparison](https://cdn1.bambulab.com/filament/filament-guide/250123/filament-guide-en.pdf) · [PLA Pure formulation and RFID](https://blog.bambulab.com/introducing-bambu-lab-pla-pure-a-filament-made-for-printing-where-you-live/)
- Check what Studio detected and correct it if needed. Pick the matching material preset for every object, then map those project filaments to the actual slots at send time. A blue PETG spool is a poor substitute for a blue PLA layer in a PLA puzzle.

## Everyday choices

| Material | What it feels like and where it works | What tends to go wrong | Feed on this A1 |
| --- | --- | --- | --- |
| [PLA](https://help.prusa3d.com/article/pla_2062) · polylactic acid | Stiff, crisp edges and little warping. Great for lettering, gears in a hand puzzle, art and checking fit. | Thin tabs can snap. Heat and long exposure to sunlight limit where it belongs. Avoid a hot dashboard. | Plain PLA and PLA Pure are good AMS Lite starting points. |
| [PETG](https://help.prusa3d.com/article/petg_2059) · glycol-modified PET | [Tougher and a little more yielding](https://prusament.com/materials/prusament-petg/) than typical PLA. Try a cable clip, plant marker or sink organizer. | More fine strings and less forgiving bridges. Can adhere very strongly to some plates. Check the plate maker's release guidance. | Use compatible unfilled PETG or PETG HF with its own preset. Dry it as specified. |
| [TPU](https://help.prusa3d.com/article/flexible-materials_2057) · thermoplastic polyurethane | Rubbery. Useful for a soft foot, bumper, flexible sleeve or grippy wheel. On the same Shore A scale, 95A is firmer than 85A. Wall thickness also changes the feel. | Soft filament can buckle in the feed path. Long bridges and support removal are difficult. | Use an **external spool** for ordinary TPU 95A. Select that source in Studio and disable AMS use for the job. |
| [PVA](https://help.prusa3d.com/article/water-soluble-bvoh-pva_167012) · polyvinyl alcohol | A temporary, water-soluble support for shapes where tools cannot reach. Water still needs a path in and out. | Picks up water readily. Frequent material swaps through one nozzle can waste substantial time and filament. | Treat as a special case. Check explicit AMS Lite approval and dry handling before planning a two-material job. Try a split model first. |

**The feeder has its own limits.** Bambu lists PLA, PETG, TPU and PVA as ideal for the **printer**. Its [AMS Lite loading warnings](https://cdn1.bambulab.com/documentation/quick-start-b5f1a684f77/A1%20Combo%20Quick%20Start_V0%28EN%29.pdf#page=25) caution against flexible TPU/TPE, moisture-affected PVA and brittle or abrasive filled filaments. Only use a specialty formulation through the feeder if the exact product explicitly supports **AMS Lite**. A generic “AMS” label is insufficient. Check the spool too — the guide lists 40–68 mm width and 53–58 mm center bore.

## Materials to recognize before buying

Bambu puts the following families outside its [recommended A1 materials](https://cdn1.bambulab.com/documentation/quick-start-b5f1a684f77/A1%20Combo%20Quick%20Start_V0%28EN%29.pdf#page=30). These are useful options for a suitably equipped printer or print service. The application examples below explain why you might eventually want one.

| Family | Example job | Main complication |
| --- | --- | --- |
| [ABS](https://help.prusa3d.com/article/abs_2058) | Warm equipment housing | Shrinkage, warping and emission controls. |
| [ASA](https://help.prusa3d.com/article/asa_1809) | Permanent sunny outdoor sign | Good UV resistance, with similar thermal management challenges to ABS. |
| [PA / nylon](https://help.prusa3d.com/article/polyamide-nylon_167188) | Wear-resistant bushing or working gear | Moisture and dimensional changes. Needs carefully controlled drying and printing. |
| [PC / polycarbonate](https://help.prusa3d.com/article/polycarbonate-pc_165812) | Heat-resistant cover | High processing temperatures and warping. |
| PET without the G | Specialty technical part | Different processing requirements from PETG. Check the exact data sheet. |
| [CF or GF blends](https://blog.bambulab.com/bambu-carbon-fiber-filaments/) | Stiff, lightweight fixture | Abrasive fill can wear a standard nozzle. A hardened nozzle alone does not resolve feeder or base-material limits. |

**Stiffness, toughness and heat resistance are different.** A dial benefits from resisting bending. A clip needs to survive bending. A soft foot should deform deliberately. For perspective, Bambu's [comparison sheet](https://cdn1.bambulab.com/filament/filament-guide/250123/filament-guide-en.pdf) reports heat deflection under a 0.45 MPa test load at 57 °C for its PLA column and 69 °C for PETG HF. Those are laboratory comparisons for those grades. They do not predict a safe temperature for your part or specify a nozzle setting.

## Keep a good spool printing well

1. **Store it dry.** Mark the bag with the material and date opened. Reseal it with fresh desiccant between uses. The open AMS Lite provides no sealed dry storage.
2. **Dry with the right instructions.** Popping, a rough bubbly surface or sudden strings can suggest moisture. Check the profile and try a known-dry sample before changing several settings. Use a suitable filament dryer and the exact maker's instructions. The two pictured PLA Pure boxes specify **55 °C for 8 hours** for drying. Other rolls can differ. [Moisture and drying guide](https://help.prusa3d.com/article/drying-filament_332086)
3. **Ventilate the work area.** Heated plastics can release particles and gases. Use effective ventilation and source controls. A low odor or an ingredient certification cannot establish that the air or a finished object is safe for a particular use. [NIOSH guidance for 3D printing](https://www.cdc.gov/niosh/bulletin/2024/safe-3d-printing.html)
4. **Print the risky feature first.** Test a single latch, a pair of mating surfaces or one small mask. Check it after it cools. Change one variable at a time and record what improved.

[Choose a project](projects.md) · [Workshop library](README.md)
