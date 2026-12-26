---
type: Workflow
title: "Sharing one Bambu Lab A1"
description: "Use Linux and Windows with one printer, keep separate logins and choose between cloud, offline and LAN printing."
tier: reference
owner: shared
sensitivity: public-ok
tags: [bambu-lab, a1, accounts, bambu-studio, lan]
timestamp: "2026-12-26T19:35:45Z"
path: 3D_printing/reference/sharing.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/reference/sharing.md"
---

# Two people, one A1

**Both people can design, slice and print.** Keep separate logins and leave the existing printer pairing alone. For ordinary Bambu cloud use, plan on one account bound to this A1 at a time. A second installation of Studio does not give a second account remote control.

As of December 26, 2026, Bambu's [A1 pairing instructions](https://cdn1.bambulab.com/documentation/quick-start-b5f1a684f77/A1%20Combo%20Quick%20Start_V0%28EN%29.pdf#page=23) describe binding the printer to an account. [Multi-account access](https://github.com/bambulab/BambuStudio/issues/11678) is an open user request. I found no documented A1 family invitation or promised release date in the [Studio releases](https://github.com/bambulab/BambuStudio/releases) or [Handy version history](https://apps.apple.com/us/app/bambu-handy/id1625671285). A feature request is no guarantee of a future feature.

## Choose the handoff

| Goal | How | What to expect |
| --- | --- | --- |
| Keep Handy and current remote access | Share the editable project through GitHub. The person with the paired account opens it in Studio and sends it. | Both people can revise the design. The paired account keeps cloud control. |
| Print independently without needing the other person's login | Slice locally for the actual A1 and export to microSD. Start at the printer. | No account switch or network change. [Studio supports printing from an SD card after slicing.](https://github.com/bambulab/BambuStudio#readme) |
| Send over the home network without Bambu cloud | If the household wants **LAN Only**, connect each trusted Studio installation locally using the printer's access code. | Bambu Handy stops working in this mode. The code grants device access. [Bambu security white paper, §2.4.1](https://cdn1.bambulab.com/trust-center/file/bambulab-security-whitepaper-en.pdf#page=16) · [Bambu on local access](https://blog.bambulab.com/updates-and-third-party-integration-with-bambu-connect/) |

**Recommended for this workshop** — keep Handy. One person can work on Linux while the other opens the latest saved project on Windows. If the paired user is busy, use the microSD route. There is no need to reset, unbind or pair again to take turns.

## Try it without starting a job

1. On either computer, download the [black window project](../third-shadow/A1/00b-window.3mf) with **Download raw file**. In Studio, open it **as a project**. Verify the full-size A1, installed nozzle, actual plate and black PLA.
2. Select **Slice plate → Preview**. Compare against the [saved estimate](../README.md#print-the-puzzle-first) of about 20 minutes, 3.6 g and zero color changes. Profile and version differences can change the estimate. Stop at Preview for practice.

Choose one route when ready to print.

- For a GitHub handoff, share the **project 3MF** and identify the version. The person at the printer checks the plate, filament mapping and Preview before sending. One person is responsible for the job from start through part removal.
- For offline printing, use **Export plate sliced file**, save to microSD, safely eject and select that **sliced** file on the A1. Confirm the correct material source and slots on the printer before starting. A project 3MF still needs slicing. Keep machine-specific sliced output out of Git.

Passwords, pairing QR codes, LAN access codes, serial numbers and device screenshots stay private. Never put them in a prompt or this public repository. The [Windows Codex setup](../printer/README.md) exposes a status check only. It is optional for printing and does not grant a second cloud login.

[Linux connection steps](../printer/linux-mint.md) · [Workshop library](README.md)
