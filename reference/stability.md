---
type: Workflow
title: "A1 table stability and vibration calibration"
description: "Distinguish surface noise from print defects and test whether the A1 table actually needs a repair, brace or different support."
tier: reference
owner: shared
sensitivity: public-ok
tags: [bambu-lab, a1, calibration, vibration, print-quality]
timestamp: "2026-12-26T19:33:02Z"
path: 3D_printing/reference/stability.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/reference/stability.md"
---

# Does the A1 need a heavier table?

**If all the feet stay planted, nothing slides and the prints look clean, skip the sandbags.** A little vibration during quick direction changes can be normal. A table that rocks on two legs, leans sideways at its joints or lets the printer creep needs attention before the next print. A photograph cannot tell us how stiff the joints are.

## Check the table in two minutes

1. With the A1 **idle and cool**, gently press alternate corners of the **table**. Watch each table foot where it meets the floor. If one lifts or taps, level the feet or use a firm, secure furniture shim. Check that the printer sits on all its own feet too.
2. Gently push the tabletop forward and sideways. If the top moves while the legs stay put, check the fasteners and frame. A suitable diagonal brace or a rigid rear panel can help a frame that sways. Use a sturdier table if the furniture cannot be braced safely.
3. Check the entire bed path, rear cable, spool movement and tubes. Bambu specifies **198 mm (7.8 in) behind** and **90 mm (3.5 in) in front** in its placement diagram. Keep the base fully supported. Check the rear wall first on a shallow desk. [A1 Combo Quick Start, PDF p. 21](https://cdn1.bambulab.com/documentation/quick-start-b5f1a684f77/A1%20Combo%20Quick%20Start_V0%28EN%29.pdf#page=21)
4. With a stable setup, watch a normal print from outside the moving parts. Look for feet lifting, an object touching the printer, or movement across the tabletop. If the printer walks or a cable catches, stop the job and fix the cause. Keep hands away from moving or hot parts.

A firm support is standard advice for moving-bed printers. [Prusa's mechanical checks](https://help.prusa3d.com/article/vibration-when-printing-mk3s-mk2-5s_2177?product=mk3) explain the surface check for another moving-bed model. Use Bambu's instructions for the A1 itself.

## What calibration can correct

The A1 moves the bed forward and back. Each reversal pushes on the frame and the table. If the whole printer moves slightly together, the distance between the nozzle and the part can stay nearly unchanged. If the gantry flexes or a tall print bends relative to the nozzle, that motion can show up in the plastic. A tabletop can also act like a loudspeaker and make a good print sound awful.

The A1 measures resonance and runs vibration calibration. Compensation helps reduce the repeating ripples called **ringing** that follow a sharp change in direction. Bed leveling addresses a different problem, the nozzle's height relative to the build surface. Neither can tighten a loose joint, restrain a sliding foot or predict someone bumping the desk. [Bambu's description of A1 calibration](https://blog.bambulab.com/best-3d-printer-for-miniatures/) · [Illustrated explanation of ringing and input shaping](https://www.klipper3d.org/Resonance_Compensation.html)

After relocating the A1 or making a substantial change to the support, run the printer's built-in calibration again in its final position. Include **Vibration Compensation** if offered. Let the printer finish undisturbed. Some noise and shaking during the routine are expected. [A1 initial calibration](https://cdn1.bambulab.com/documentation/quick-start-b5f1a684f77/A1%20Combo%20Quick%20Start_V0%28EN%29.pdf#page=23) The input-shaping article explains the physics. Its commands are for Klipper firmware, so leave those out of the A1 workflow.

## Would sandbags help?

Weight and stiffness do different jobs. In a simple spring-and-mass model, adding mass lowers the natural frequency while increasing stiffness raises it. Shifting a resonance can move it closer to a printer motion or farther away. The location of the weight also matters. [Penn State's animated demonstrations](https://www.acs.psu.edu/drussell/Demos/multi-dof-springs/multi-dof-springs.html)

Bags resting on the floor beside a leg transfer little weight to the table. Hanging bags can swing. Neither fixes a loose joint. **Fix the feet and joints first.** If a rigid table still vibrates objectionably and has a load-rated, securely attached low shelf, a small secured load there is an optional experiment. Stay within both shelf and table ratings, including the machine and spools. Skip the experiment if the ratings are unknown. A quieter room is a valid benefit even when accuracy stays the same.

## A small experiment for two people

If the table passes the safety checks, use a visible corner and a functional fit as independent tests. The [Garden Spin Mini fit test](../knicks/print/Garden%20Spin%20Mini%20-%2000%20Fit%20Test.3mf) includes a small sign and slot plus a pin and sleeve. [See the four pieces](../knicks/images/Garden%20Spin%20Mini%20-%20Fit%20Test.png). A plain single-color rectangular part with sharp vertical corners also works for ringing.

1. **A.** With the usual setup calibrated, slice once and print one sample. Mark its underside. Let it cool. Photograph the flat wall just past a corner with light shining across it. Try the sign in its slot and the sleeve on the pin.
2. **B.** Change just the support, for example by moving to a known rigid bench. Recalibrate there too. Reuse the same sliced file on the same A1 with the same spool, profile, speed, bed position and orientation. Let the second sample cool.
3. **Compare blind.** Have one person shuffle the samples and the other pick the cleaner corner and better fit without seeing the markings. Keep the light angle fixed. With calipers, measure the same flat width three times per part. If the difference is as small as your repeat readings vary, call it inconclusive. Repeat the prints if the result would drive a purchase.

| Observation | What to do next |
| --- | --- |
| Noise changes but fit and corners look the same | Keep the setup you prefer. There is no demonstrated accuracy gain. |
| Fading echoes after corners repeatedly improve on the rigid bench | Stiffen the original table or use the bench. Recalibrate in the final location. |
| Both setups show similar echoes | Check the printer's calibration and mechanical maintenance guidance. Try lower acceleration separately. |
| Only tall, slender parts wobble near the top | Check bed adhesion and part stiffness. Try slowing the upper layers or altering orientation. A short sample cannot certify a tall print. |
| A whole layer abruptly steps sideways | Check for collisions, loose parts or obstructed travel before continuing. A layer shift needs a separate diagnosis. |

[Workshop library](README.md) · [Project trials and print log](projects.md#keep-a-short-record)
