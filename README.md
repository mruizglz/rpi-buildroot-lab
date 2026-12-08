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
| PDF | https://mruizglz.github.io/rpi-buildroot-lab/downloads/EmbeddedLinuxRPI.pdf (also attached to the [v2025 release](https://github.com/mruizglz/rpi-buildroot-lab/releases/tag/v2025)) |

Both are generated automatically from the `docs/` folder by GitHub Actions on every push to `main`. Pull requests are built and checked, but not published.

## Student repository

Each student works in their own repository, created in Lab 0 from the template
[**rpi-student-template**](https://github.com/mruizglz/rpi-student-template) with *Use this template*
and named `<lab session>-rpi-<name>.<surname>`. It contains:

- `buildroot/`: Buildroot 2025.02.20 as a git submodule, so every student builds with the same version.
- `br2-external/`: the student's Buildroot customisation, starting from `upm_rpi4_defconfig`, with the board files (`config.txt`, `linux.fragment`, `post-build.sh`, root filesystem overlay) and the package of the lab application.
- `src/accel-mpu/`: the accelerometer program of Lab 1.
- `latex/`: the report and the presentation in LaTeX, ready for Overleaf.

Every configuration change is saved with `make savedefconfig` and committed, each lab ends with a git tag (`lab0` … `lab6`), and every image records in `/etc/upm-build-info` the commit it was built from.

## What you will do

| Lab | Work |
| --- | --- |
| 0 | Ubuntu, the terminal and git: create your repository from the template, first commit and tag. |
| 1 | Raspberry Pi OS: read a 3-axis accelerometer (MPU-6000) over I²C with a C program, developed with VS Code Remote-SSH. |
| 2 | Configure and build a complete embedded Linux system with **Buildroot** (cross toolchain, kernel, root filesystem, SD card image) and boot it with the serial console. |
| 3 | Make it yours: configuration changes in git, Ethernet and Wi-Fi, traceability of each image. |
| 4 | Cross-compile, deploy and debug your application from the host PC with **VS Code** and `gdbserver`. |
| 5 | Package your application so that Buildroot builds it into the image. |
| 6 | Customise the Linux kernel with a configuration fragment. |
| IoT | Final project: an IoT application with a UDP client on the Raspberry Pi, a server on the PC and, optionally, ThingsBoard. |

The course ends with a report and a presentation, both in LaTeX, built from the student repository.

## Contents

| Chapter | Topic |
| --- | --- |
| [1. Ubuntu, the terminal and git (Lab 0)](https://mruizglz.github.io/rpi-buildroot-lab/ubuntu-basics.html) | Login, terminal, files, nano and vi, permissions and sudo, git; first commit and the `lab0` tag |
| [2. Getting started with RPI](https://mruizglz.github.io/rpi-buildroot-lab/gettingstartedrpi.html) | Raspberry Pi OS installation, SSH and serial access, compiling C/C++ with make, I²C accelerometer (Lab 1) |
| [3. Embedded Linux with RPI](https://mruizglz.github.io/rpi-buildroot-lab/rpi-tutorial.html) | Buildroot from your git repository, build, SD card, boot and serial console with PuTTY, Ethernet, Wi-Fi, kernel configuration fragment |
| [4. VS Code](https://mruizglz.github.io/rpi-buildroot-lab/vscode.html) | Remote-SSH with Raspberry Pi OS; cross-compiling and remote debugging with the Buildroot toolchain and `gdbserver` |
| [5. IoT application](https://mruizglz.github.io/rpi-buildroot-lab/iot-application.html) | Final project: UDP client on the Raspberry Pi and server on the PC, sensor data and statistics, optional ThingsBoard integration with MQTT |
| [6. Concept diagrams](https://mruizglz.github.io/rpi-buildroot-lab/concepts.html) | One diagram per step of the course |
| [Appendix A: Virtual machine](https://mruizglz.github.io/rpi-buildroot-lab/virtualmachine.html) | Preparing an Ubuntu 24.04 virtual machine and the host packages |
| [Appendix B: Manual Buildroot configuration](https://mruizglz.github.io/rpi-buildroot-lab/annex-manual-config.html) | Downloading Buildroot and configuring every option by hand |
| [Appendix C: Eclipse/CDT](https://mruizglz.github.io/rpi-buildroot-lab/eclipse.html) | Alternative IDE: cross-compiling and remote debugging with Eclipse |
| [Appendix D: Glossary](https://mruizglz.github.io/rpi-buildroot-lab/glossary.html) | Acronyms and technical words used throughout the course |

## Hardware and software

| Item | Version used in the course |
| --- | --- |
| Board | Raspberry Pi 4 Model B (Broadcom BCM2711, 4 × Cortex-A72) |
| Sensor | MPU-6000/MPU-6050 accelerometer module on I²C (address 0x68) |
| Serial console | USB-TTL 3.3 V adapter (FTDI TTL-232R-3V3) and PuTTY |
| Host PC | Ubuntu 24.04 LTS, on the lab PC or in a VMware virtual machine |
| Build system | [Buildroot 2025.02.20](https://buildroot.org/) (LTS, supported until March 2028) |
| Toolchain | Buildroot internal toolchain: GCC 13.4, glibc 2.41, GDB 15 |
| Kernel | Raspberry Pi Linux 6.6.28 (`rpi-6.6.y`) |
| IDE | Visual Studio Code (Eclipse/CDT in Appendix C) |

## Repository layout

```
docs/                  Sphinx sources of the documentation (reStructuredText)
docs/rpi/media/        Screenshots and photos used in the chapters
docs/diagrams/         Concept diagrams, editable with draw.io (*.drawio.svg)
docs/_static/logos/    UPM and ETSIST logos
src/                   Placeholder for example code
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

Changes go through pull requests: create a branch, commit, and open a PR against `main`. The workflow builds the HTML and the PDF for every PR, and publishes them when the PR is merged into `main`.

## Author and licence

Mariano Ruiz, Universidad Politécnica de Madrid.

The tutorial text is licensed under a [Creative Commons Attribution-ShareAlike 4.0 International License](http://creativecommons.org/licenses/by-sa/4.0/). See [LICENSE](LICENSE) for the repository licence.
