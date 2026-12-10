# Jetson Orin Nano Super — Hybrid Edge-Cloud Vision Agent

An edge AI vision project running on the **NVIDIA Jetson Orin Nano Super Developer Kit (JetPack 7.2 / Ubuntu 24.04)**, configured and developed from a macOS workstation.

## Hardware & Resources
* **Compute:** NVIDIA Jetson Orin Nano Super Developer Kit (`945-13766-0005-000`)
* **OS & SDK:** JetPack 7.2 (L4T `39.2.1`, Ubuntu 24.04, CUDA 13) — [NVIDIA Jetson Orin Nano User Guide](https://nvidia.com)
* **Primary Storage:** Crucial 1TB M.2 2280 NVMe SSD (`CT1000`)
* **Installer Media:** microSD card + dual-connector **UGREEN USB-C / USB-A card reader**
* **Display & Adapters:** Waveshare HDMI Display + **Active DisplayPort-to-HDMI adapter**
* **Input:** Compact wireless keyboard with **2.4GHz USB-A dongle**
* **Development Host:** macOS (flashed via Balena Etcher; connected post-setup via USB-C `192.168.55.1`)

## Repository Structure
```text
├── docs/
│   └── jetpack-7-setup.md      # Full macOS-to-Jetson JetPack 7.2 NVMe setup & troubleshooting guide
├── src/
│   └── ...                     # Edge inference & cloud vision agent scripts
├── requirements.txt
└── README.md
```

## Setup & Troubleshooting Guide
Installing JetPack 7.2 onto an NVMe SSD from a Mac—without an Ubuntu host PC—involves a few hardware and UEFI boot quirks (such as using a 2.4GHz USB dongle for BIOS navigation and resolving the `Failed to boot recovery:0 partition` / `OS Chain Status` trap after installation).

* **Full Step-by-Step Guide:** [docs/jetpack-7-setup.md](docs/jetpack-7-setup.md)
* **Blog Article:** *(Paste your Hashnode or Dev.to article link here once published)*
