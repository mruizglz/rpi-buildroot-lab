<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/_static/logos/upm-etsist-dark.png">
    <img src="docs/_static/logos/upm-etsist.png" alt="Universidad Politécnica de Madrid · ETS de Ingeniería y Sistemas de Telecomunicación" width="460">
  </picture>
</p>

<h1 align="center">Embedded Systems Design using Raspberry Pi</h1>

<p align="center">
  Laboratory documentation for building an Embedded Linux system for the Raspberry Pi 4 with Buildroot<br>
  <b>Universidad Politécnica de Madrid</b> · <b>ETS de Ingeniería y Sistemas de Telecomunicación</b>
</p>

<p align="center">
  <a href="https://github.com/mruizglz/rpi-buildroot-lab/actions/workflows/documentation.yml"><img src="https://github.com/mruizglz/rpi-buildroot-lab/actions/workflows/documentation.yml/badge.svg" alt="Documentation build"></a>
  <img src="https://img.shields.io/badge/Buildroot-2025.02.20%20LTS-blue" alt="Buildroot 2025.02.20 LTS">
  <img src="https://img.shields.io/badge/board-Raspberry%20Pi%204%20Model%20B-c51a4a" alt="Raspberry Pi 4 Model B">
  <img src="https://img.shields.io/badge/host-Ubuntu%2024.04%20LTS-e95420" alt="Ubuntu 24.04 LTS">
</p>

## Documentation

| Format | Link |
| --- | --- |
| HTML (always the latest version) | https://mruizglz.github.io/rpi-buildroot-lab/ |
| PDF | https://github.com/mruizglz/rpi-buildroot-lab/releases/download/v2025/EmbeddedLinuxRPI.pdf |

Both are generated automatically from the `docs/` folder by GitHub Actions on every change to `main`.

## What you will do

Starting from a Raspberry Pi with Raspberry Pi OS, the labs take you through building your own minimal Linux system and developing applications for it:

1. Use the Raspberry Pi with Raspberry Pi OS and read a 3-axis accelerometer over I²C with a C program.
2. Configure and build a complete embedded Linux system with **Buildroot**: cross toolchain, Linux kernel, root filesystem and a bootable SD card image.
3. Boot it on the Raspberry Pi 4, log in through the serial console and bring up Ethernet and Wi-Fi.
4. Cross-compile, deploy and debug applications from the host PC with **VS Code** and `gdbserver`.
5. Customise the Linux kernel configuration.

## Contents

| Chapter | Topic |
| --- | --- |
| [Lab 0: Ubuntu, the terminal and git](https://mruizglz.github.io/rpi-buildroot-lab/ubuntu-basics.html) | Basic use of Ubuntu and the terminal, nano and vi, sudo, git; first commit and the `lab0` tag |
| [Getting started with RPI](https://mruizglz.github.io/rpi-buildroot-lab/gettingstartedrpi.html) | Raspberry Pi OS, SSH and serial access, I²C accelerometer in C |
| [Embedded Linux with RPI](https://mruizglz.github.io/rpi-buildroot-lab/rpi-tutorial.html) | Buildroot configuration and build, SD card, boot, network, Wi-Fi, kernel |
| [VS Code](https://mruizglz.github.io/rpi-buildroot-lab/vscode.html) | Remote development and cross-debugging with VS Code |
| [Concept diagrams](https://mruizglz.github.io/rpi-buildroot-lab/concepts.html) | One diagram per step of the course |
| [Appendix A: Virtual machine](https://mruizglz.github.io/rpi-buildroot-lab/virtualmachine.html) | Preparing the Ubuntu 24.04 VM and the host packages |
| [Appendix B: Manual Buildroot configuration](https://mruizglz.github.io/rpi-buildroot-lab/annex-manual-config.html) | Downloading Buildroot and configuring every option by hand |
| [Appendix C: Eclipse/CDT](https://mruizglz.github.io/rpi-buildroot-lab/eclipse.html) | Alternative IDE: cross-compiling and remote debugging with Eclipse |
| [Appendix D: Glossary](https://mruizglz.github.io/rpi-buildroot-lab/glossary.html) | Acronyms and technical words used throughout the course |

## Hardware and software

| Item | Version used in the course |
| --- | --- |
| Board | Raspberry Pi 4 Model B (Broadcom BCM2711, 4 × Cortex-A72) |
| Serial console | USB-TTL 3.3 V adapter (FTDI cable) |
| Sensor | MPU accelerometer on I²C |
| Host | Ubuntu 24.04 LTS virtual machine (VMware) |
| Build system | [Buildroot 2025.02.20](https://buildroot.org/) (LTS, supported until March 2028) |
| Toolchain | Buildroot internal toolchain: GCC 13, glibc, GDB 15 |
| Kernel | Raspberry Pi Linux 6.6 |

## Repository layout

```
docs/                  Sphinx sources of the documentation (reStructuredText)
docs/rpi/media/        Screenshots and photos used in the chapters
docs/diagrams/         Concept diagrams: SVG files and the Python script that generates them
docs/_static/logos/    UPM and ETSIST logos
.github/workflows/     Build of the HTML site and the PDF, publication to GitHub Pages
```

## Building the documentation locally

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install "sphinx==8.2.3" "sphinx_rtd_theme==3.0.2" "myst_parser==4.0.1" \
            "sphinx-simplepdf==1.7.0" "weasyprint==70.0"

sphinx-build -b html docs _build/html      # HTML site in _build/html/index.html
sphinx-build -M simplepdf docs _build      # PDF in _build/simplepdf/
```

The diagrams are draw.io files (`docs/diagrams/*.drawio.svg`): open one with draw.io (desktop, [app.diagrams.net](https://app.diagrams.net) or the *Draw.io Integration* extension of VS Code), save it with the same name and commit it. Colours and style are described in [docs/diagrams/README.md](docs/diagrams/README.md).

## Contributing

Changes go through pull requests: create a branch, commit, and open a PR against `main`. The workflow builds the HTML and the PDF for every PR, and publishes them when the PR is merged.

## Author and licence

Mariano Ruiz, Universidad Politécnica de Madrid.

The tutorial text is licensed under a [Creative Commons Attribution-ShareAlike 4.0 International License](http://creativecommons.org/licenses/by-sa/4.0/). See [LICENSE](LICENSE) for the repository licence.
