# Setting Up the NVIDIA Jetson Orin Nano Super Developer Kit with JetPack 7.2 (From a Mac)

Getting started with edge AI on the **NVIDIA Jetson Orin Nano Super Developer Kit** is exciting—until you realize most setup guides assume you have a spare x86 Ubuntu desktop, a standard HDMI monitor, and plenty of patience for trial and error.

If you are setting up the Jetson Orin Nano Super (Part Number `945-13766-0005-000`) using a **Mac**, a **Crucial 1TB NVMe SSD (`CT1000`)**, a **microSD card**, and a **Waveshare display**, you might hit a few confusing roadblocks. Here is the complete checklist of hardware and tools I used, followed by the exact fixes that finally got me to the Ubuntu 24.04 desktop.

## Complete Hardware & Resources Checklist

Before starting, gather these components so you don't get stuck mid-installation:

* **Compute Board:** NVIDIA Jetson Orin Nano Super Developer Kit (`945-13766-0005-000`, includes 19V power supply)
* **Primary Target Storage:** Crucial 1TB M.2 2280 NVMe SSD (`CT1000`, installed in the bottom primary Key M slot)
* **Temporary Installer Media:** 16 GB+ microSD card (or a 16 GB+ USB flash drive)
* **Card Reader / Converter:** Dual-connector **UGREEN microSD card reader** (with **USB-C** for Mac flashing and **USB-A** for booting on the Jetson)
* **Display & Video Adapter:** Waveshare HDMI display + **Active DisplayPort-to-HDMI adapter** + HDMI cable
* **Input Device:** Compact wireless keyboard with a **2.4GHz USB-A dongle** (required for UEFI/BIOS navigation)
* **Host Computer & Software:** macOS computer with **Balena Etcher** installed and the **JetPack 7.2 ISO** downloaded from the [NVIDIA Jetson Orin Nano User Guide](https://nvidia.com)
* **Post-Setup Cable (Optional):** USB-C data cable for connecting the Jetson (`192.168.55.1`) to your Mac via SSH or Screen Sharing

## 1. JetPack 6 vs. JetPack 7: Knowing Which One Your Board Supports

When you check the official [NVIDIA Jetson Orin Nano User Guide](https://nvidia.com), you immediately run into two different paths:
* **JetPack 6:** Direct `.img` flash to a microSD card.
* **JetPack 7.2:** An ISO installer that runs from an external installation drive and installs onto your target storage (either an NVMe SSD or a microSD card).

**How to tell without guessing:**
1. Power on the Jetson and look at the firmware number printed at the top of the screen when the NVIDIA logo appears (or press `Esc` at boot to open the UEFI menu).
2. **Check your version:** Older `945-13766-0000-000` kits often ship with `35.x` firmware and require a JetPack 6 update step first. However, the newer **Super Developer Kit (`945-13766-0005-000`)** ships with **`36.4` firmware** out of the box—meaning you can jump straight to **JetPack 7.2** and install directly onto an NVMe SSD without needing a Linux host PC or NVIDIA SDK Manager.

## 2. Essential Connectors & Why a 2.4GHz USB Dongle Matters

Because a MacBook’s USB-C ports are video *outputs* only, you cannot use a Mac as a monitor or keyboard via SSH during the initial boot and installation screens—networking simply isn't active yet.

To get through the first-time setup, having the right physical connectors makes all the difference:
* **Display Connection:** A **Waveshare HDMI display** connected to the Jetson's DisplayPort output using an **active DisplayPort-to-HDMI adapter** (passive adapters frequently leave Jetson screens blank during early boot).
* **Why a 2.4GHz USB Dongle Keyboard Is Crucial:** A Bluetooth-only keyboard will **not** work in the UEFI boot menu or during the Ubuntu installer because Bluetooth drivers haven't loaded yet. Using a **compact wireless keyboard with a 2.4GHz USB-A dongle** gives you true plug-and-play control from the very first second the NVIDIA logo appears.
* **After Ubuntu Boots:** Once installation finishes and Ubuntu is running, you can finally switch to your Mac—just plug a single **USB-C data cable** between your Mac and the Jetson (`192.168.55.1`) to control it via SSH or Screen Sharing.

## 3. Flashing JetPack 7.2: USB Flash Drive vs. microSD Card (and the UGREEN Converter)

JetPack 7.2 works like a standard PC installer—it requires temporary installation media to write the operating system onto your target drive (whether you choose to install Ubuntu onto an **NVMe SSD** or another **microSD card**).

* **Option A (Standard USB Flash Drive):** Flash the JetPack 7.2 `.iso` onto a 16 GB+ USB flash drive and plug it into the Jetson.
* **Option B (Reusing a microSD Card with a Dual-Connector Reader):** If you already bought a **microSD card** and don't want to buy a separate USB thumb drive, you can use it as your installer media instead. In my case, I flashed the JetPack 7.2 `.iso` onto my microSD card using **Balena Etcher** on my Mac via a **UGREEN card reader**. Luckily, my UGREEN converter features **both USB-C and USB-A connectors**—allowing me to plug the USB-C end into my Mac for flashing, and then plug the **USB-A end** directly into one of the Jetson's blue USB-A ports to boot the installer cleanly onto my NVMe SSD.

## 4. Don't Panic at `"Installing many packages, wait for 15 mins"`

During installation, the progress bar pauses on a message reading:

```text
installing many packages, wait for 15 mins
```

* **No internet is required for this step:** All the heavy NVIDIA SDK libraries (CUDA, TensorRT, cuDNN) are already bundled inside the 5 GB ISO file.
* **Be patient:** It easily takes **15 to 25 minutes** to unpack and configure everything onto the NVMe SSD. Leave the power alone and let it finish until it prompts you to reboot.

## 5. Troubleshooting the Post-Install Trap: `Shell>` and `Failed to boot recovery:0 partition`

This was the biggest hurdle of the entire setup. After the installation finished and I unplugged the UGREEN microSD installer, my Jetson booted straight into the `Shell>` prompt instead of Ubuntu:
* Selecting my **Crucial `CT1000` NVMe SSD** in Boot Manager just flashed the screen and bounced back to the menu.
* Trying to boot manually via `EFI\ubuntu\grubaa64.efi` threw a `Failed to boot recovery:0 partition` error—even though the NVIDIA startup logo now showed that my firmware had successfully upgraded from `36.4` to **`39.2`**.

### The 30-Second Fix
When the Jetson reboots after a JetPack 7.2 NVMe install, its UEFI bootloader can accidentally flag the new OS boot chain as `"Unbootable"` and fall back to an empty recovery partition.

1. Reboot and repeatedly press `Esc` at the NVIDIA logo to enter the UEFI menu.
2. Go to **Device Manager** -> **NVIDIA Configuration** -> **L4T Configuration**.
3. Change **OS Chain A Status** from **`Unbootable`** back to **`Normal`**.
4. Press `F10` to save, return to the main menu, and select **Reset**.

Instantly, the Jetson booted straight into the Ubuntu 24.04 welcome wizard.

## 6. Final Setup Choices: Keyboard Layout & Ubuntu Pro

Once you reach the Ubuntu setup wizard, two quick choices get you to the finish line:
* **Keyboard Layout:** Select **`English (US)`**—if you aren't sure which variant matches your physical keyboard, the Ubuntu installer includes a handy **interactive keyboard preview** right on screen so you can visually verify your key layout before continuing.
* **Ubuntu Pro:** It is free for personal use on up to 5 devices, but it is purely for 10-year enterprise security patching. Clicking **Skip for now** has zero impact on JetPack, CUDA, or your AI projects.

## Final Thoughts

Setting up the Jetson Orin Nano Super from a Mac has a steep initial learning curve—especially navigating UEFI boot flags, display adapters, and ISO installers—but once that `OS Chain Status` switch is flipped to `Normal`, you end up with a fast, NVMe-powered Ubuntu 24.04 edge AI workstation ready for building projects.
