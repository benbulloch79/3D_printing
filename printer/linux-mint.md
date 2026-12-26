---
type: Workflow
title: "Connect the Bambu Lab A1 to Linux Mint Cinnamon"
description: "Install Bambu Studio on Mint, choose the connection method and verify A1 and AMS Lite status without printing."
tier: reference
owner: shared
sensitivity: public-ok
tags: [3d-printing, bambu-lab, a1, linux-mint, bambu-studio]
timestamp: "2026-12-26T19:33:54Z"
path: 3D_printing/printer/linux-mint.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/printer/linux-mint.md"
---

# Connect the Bambu Lab A1 to Linux Mint Cinnamon

[Sharing one printer across accounts and computers](../reference/sharing.md) · [Workshop library](../reference/README.md)

Install **Bambu Studio** on the Mint computer and let it install the **Bambu networking plug-in**. Once you can see the A1's live temperatures and AMS Lite slots in Studio, you're connected. You can check this without starting a print.

If the A1 already works from another computer or phone, **leave its account and network settings alone**. You can add a computer without resetting the printer. Skip the Windows scripts in this folder. You don't need a Linux printer driver, Node.js or Codex to print.

## 1. Install Bambu Studio

In Cinnamon, open **Menu → Software Manager**, search for **Bambu Studio** and select the [Flathub package](https://flathub.org/apps/com.bambulab.BambuStudio). Check that the application ID is `com.bambulab.BambuStudio`. Click **Install**, then launch **Bambu Studio** from the Mint menu.

If it doesn't show up in Software Manager, press **Ctrl+Alt+T** and run these commands one at a time. Review the installation prompt and confirm the app and its dependencies.

```bash
flatpak install flathub com.bambulab.BambuStudio
flatpak run com.bambulab.BambuStudio
```

Either method installs the same community-maintained package linked by [Bambu Lab](https://github.com/bambulab/BambuStudio/releases). [Linux Mint includes Flatpak](https://flathub.org/en/setup/Linux%20Mint) from version 18.3 onward.

## 2. Set up Studio

1. In the setup wizard, choose your region and **Bambu Lab A1**. The **A1 mini** is a different printer. Choose **0.4 mm** for the stock nozzle, or match the nozzle actually fitted.
2. Select the filament types you have. The projects here use PLA. Match the plate selection to the physical plate, usually **Textured PEI Plate** for these projects.
3. Accept the **Bambu networking plug-in** installation when Studio offers it. Stay online until the download finishes. If you skipped it, open **Device** and follow the plug-in prompt. Restart Studio if requested.

Choosing the A1 profile tells Studio how to slice a model. The next step connects it to the physical printer.

## 3. Pick the connection that matches the printer

### The A1 already appears in Bambu Handy

Open **Bambu Studio → Sign in** and use the Bambu account and region that already show the A1 in Handy. Open **Device**, expand the printer list and select the A1. Both the PC and printer need internet access for this route.

If the printer belongs to someone else's Bambu account, leave the pairing in place. You can slice without signing in. Share the editable project with the paired user or [export a sliced plate to microSD](../reference/sharing.md#try-it-without-starting-a-job) to print independently. Keep passwords private.

### The A1 is new and has never been paired

1. Follow the [A1 with AMS Lite quick start](https://cdn1.bambulab.com/documentation/quick-start-b5f1a684f77/A1%20Combo%20Quick%20Start_V0%28EN%29.pdf) to finish assembly. On the printer screen, join your home **2.4 GHz Wi-Fi** network.
2. Install [Bambu Handy](https://bambulab.com/download) on a phone. Sign in to the account that will own the printer. Use Handy to scan the pairing QR code on the A1 screen and complete the prompts. Finish the printer's initial calibration.
3. Sign in to Studio on Mint with that same account and region. Select the A1 under **Device**.

### The A1 is already in LAN Only mode

Use this route when you're on the printer's local network. Switching a shared printer to LAN Only can interrupt cloud access and Handy monitoring. Leave its current mode in place unless the owner wants to change it.

1. Connect the computer to the same home network as the A1. Ethernet or 5 GHz Wi-Fi is fine for the computer if it can reach the printer. Avoid guest Wi-Fi.
2. On the A1 touchscreen, look under **Settings → Wi-Fi / WLAN** for the current IP address and the LAN access code. Menu labels vary by firmware.
3. In Studio, open **Device** and expand the printer list. Select the local A1 and enter its access code. If discovery misses it, look for **Connect with Access Code** or **Bind with Access Code** and enter the IP address and code manually. If prompted for the serial number, check **Device / About** on the A1.
4. Enter the code only in Studio. Keep it, the serial number and pairing screenshots out of this public repository. Leave [Developer Mode](https://blog.bambulab.com/updates-and-third-party-integration-with-bambu-connect/) off.

## 4. Confirm the connection without printing

Under **Device**, compare the printer name, current state and nozzle and bed temperatures with the A1 screen. Check that the four AMS Lite slots appear and compare the loaded materials and colors with the spools. A manually entered spool color may need correcting. **If the live readings match, setup is complete.**

For a small practice slice, open [Third Shadow's Window](../third-shadow/A1/00b-window.3mf) on GitHub and click **Download raw file**. In Studio, use **File → Open Project** and keep the project settings. Check the A1, nozzle, plate and black PLA, then choose **Slice plate → Preview**. The [saved estimate](../README.md#print-the-puzzle-first) is about **20 minutes, 3.6 g and zero color changes**. Stop at Preview for a dry run.

When you're ready to print, check that the bed is clear and the plate is seated. Choose **Print plate**, verify the destination A1, enable **Use AMS** if printing from the AMS Lite and match the project filament to the actual spool slot. Confirm the job only when ready and watch the first layer.

## If something goes wrong

| What you see | What to try |
| --- | --- |
| Flatpak can't find Flathub | Run `flatpak remotes`. If Flathub is missing, follow the [Flatpak remote setup](https://docs.flatpak.org/en/latest/using-flatpak.html#add-a-remote), then retry the install. |
| Studio opens but the networking plug-in fails | Check internet access, quit Studio, run `flatpak update com.bambulab.BambuStudio` and reopen it. Retry the plug-in prompt. |
| Handy sees the A1 but Studio doesn't | Check the account and region on both devices, confirm the plug-in installed and refresh the **Device** list. Leave the existing pairing intact. |
| A local connection times out | Recheck the IP address and code on the printer. Guest isolation or a VPN can prevent local discovery. Try the manual connection above. Keep the firewall enabled. |
| You need to print offline | Slice for the A1, use **Export plate sliced file** to save the sliced output to microSD, safely eject it and select the file on the printer. A project 3MF still needs slicing. [Bambu Studio's Linux and networking notes](https://github.com/bambulab/BambuStudio#readme) explain the offline option. |
