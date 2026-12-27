.. _ch-glossary:

Appendix E. Glossary
====================

This appendix explains the acronyms and the technical words used in this
documentation. In the other chapters, the first time a word appears it links
here.

Acronyms
--------

.. glossary::
   :sorted:

   ADC
      Analog-to-Digital Converter. Converts a voltage, for example the
      current of a photodiode, into a number. The TCS34725 has one 16-bit ADC
      per colour channel.

   ARM
      Advanced RISC Machines. Family of processors designed by Arm. The
      Raspberry Pi 4 has four ARM Cortex-A72 cores, which use the 64-bit
      architecture called *AArch64*.

   CDT
      C/C++ Development Tooling. The part of Eclipse for C and C++ projects.

   CPU
      Central Processing Unit. The processor that runs the programs.

   DHCP
      Dynamic Host Configuration Protocol. A server on the network (for
      example, your router) gives each device its :term:`IP` address
      automatically.

   DTB
      Device Tree Blob. Compiled :term:`device tree`, read by the kernel at
      boot. Its files end in ``.dtb``.

   ELF
      Executable and Linkable Format. Format of the programs and libraries
      in Linux.

   FAT32
      File Allocation Table, 32 bits. Filesystem of the boot partition of
      the microSD card. Windows, macOS and Linux can all read it.

   GCC
      GNU Compiler Collection. The C and C++ compiler used in this course.
      The :term:`cross-compiler` built by Buildroot is a GCC.

   GDB
      GNU Debugger. Runs a program step by step and shows its variables.
      To debug a program on the Raspberry Pi from the host PC, ``gdb`` on
      the host PC talks to ``gdbserver`` on the Raspberry Pi.

   GPIO
      General Purpose Input/Output. Pins of the 40-pin header of the
      Raspberry Pi that a program can read or set. Some of them also carry
      the :term:`UART` and the :term:`I2C` bus.

   GPL
      GNU General Public License. Free software licence of Linux, Buildroot
      and most of the software in the image.

   GPU
      Graphics Processing Unit. The part of the processor that generates
      the image for the screen. In the Raspberry Pi it also starts the boot.

   I2C
      Inter-Integrated Circuit. Two-wire bus that connects the accelerometer
      to the Raspberry Pi. In Linux it is the device ``/dev/i2c-1``.

   IDE
      Integrated Development Environment. Program to edit, compile and
      debug code, such as Visual Studio Code or Eclipse.

   IoT
      Internet of Things. Devices with sensors, connected to a network, that
      send their data to a server or to a platform such as ThingsBoard.

   IP
      Internet Protocol. Every device on a network has an IP address, such
      as ``192.168.1.100``, used to reach it with ``ping`` or :term:`SSH`.

   LTS
      Long Term Support. A version that receives fixes for several years.
      Buildroot 2025.02 and Ubuntu 24.04 are LTS versions.

   MAC
      Media Access Control address. Unique hardware address of a network
      interface, such as ``dc:a6:32:12:34:56``.

   MMU
      Memory Management Unit. Part of the processor that gives each program
      its own memory space.

   MQTT
      Message Queuing Telemetry Transport. Light protocol for IoT devices: a
      client publishes messages on a *topic* to a server called *broker*.
      ``mosquitto_pub`` is an MQTT client.

   OS
      Operating System. Linux, Windows and macOS are operating systems.

   RGB
      Red, Green, Blue. A colour described by the amount of each of the three
      primary colours, usually from 0 to 255.

   RAM
      Random Access Memory. The working memory of a computer. Its content is
      lost when the power is turned off.

   ROM
      Read-Only Memory. Memory that keeps its content without power. The
      BCM2711 starts from a small boot ROM inside the chip, which loads the
      bootloader from an EEPROM (a ROM that can be rewritten) on the board.

   RS232
      Serial communication standard. The USB-RS232 adapter of the lab
      connects the :term:`UART` of the Raspberry Pi to a :term:`USB` port of
      the host PC, to open the serial console.

   SCP
      Secure Copy. Copies files between computers over :term:`SSH`:
      ``scp program root@<ip>:/root/``.

   SD
      Secure Digital. The microSD card holds the operating system of the
      Raspberry Pi: a :term:`FAT32` boot partition and the
      :term:`root filesystem`.

   SDK
      Software Development Kit. Set of tools and libraries to develop
      programs for a system. Buildroot can generate one with its
      :term:`toolchain`.

   SoC
      System on Chip. A single chip with the processor, the :term:`GPU`, the
      memory controller and the peripherals. The Raspberry Pi 4 uses the
      Broadcom BCM2711 SoC.

   SPI
      Serial Peripheral Interface. Another bus for sensors and peripherals,
      faster than :term:`I2C`.

   SSH
      Secure Shell. Opens a terminal on another computer over the network:
      ``ssh root@<ip>``. Also used by :term:`SCP` and by Visual Studio Code
      to work on the Raspberry Pi.

   SSID
      Service Set Identifier. The name of a Wi-Fi network.

   TTL
      Transistor-Transistor Logic. In this course, the 3.3 V voltage levels
      of the serial line of the Raspberry Pi. A USB-TTL cable connects it to
      the host PC.

   UART
      Universal Asynchronous Receiver-Transmitter. Serial port of the
      Raspberry Pi, used as the console to see the boot messages and log in.

   UDP
      User Datagram Protocol. Sends independent messages (*datagrams*) over
      :term:`IP`, without a connection and without guaranteeing delivery. The
      IoT application uses it between the Raspberry Pi and the host PC.

   USB
      Universal Serial Bus.

   VM
      Virtual Machine. A computer simulated by a program (VMware Workstation
      Player) running on a real one. See :term:`host PC`.

Terms
-----

.. glossary::
   :sorted:

   host PC
      The computer where you develop and build: Ubuntu on the lab PC or in
      a :term:`VM`. See also :term:`target`.

   target
      The system you build software for: the Raspberry Pi. Its processor
      (:term:`ARM`) is different from the one of the :term:`host PC` (x86).

   toolchain
      The compiler, linker, libraries and debugger used to build programs
      for the :term:`target`. Buildroot builds it in ``output/host/``.

   cross-compiler
      A compiler that runs on the :term:`host PC` and generates programs for
      the :term:`target`, for example ``aarch64-linux-gcc``.

   Buildroot
      Tool that builds a complete embedded Linux system from source: the
      :term:`toolchain`, the :term:`kernel`, the :term:`root filesystem` and
      the microSD card image.

   package
      A piece of software that Buildroot knows how to download, build and
      install, such as ``openssh`` or your own program.

   defconfig
      Short configuration file with only the options that differ from the
      defaults. Your Buildroot configuration is
      ``br2-external/configs/upm_rpi4_defconfig``, written by
      ``make savedefconfig``.

   BR2_EXTERNAL tree
      A folder with your own Buildroot configurations, board files and
      packages, kept outside the Buildroot source. In your repository it is
      ``br2-external/``.

   kernel
      The core of the operating system. It manages the processor, the
      memory and the devices, and starts the first program. In this course,
      the Linux kernel of the Raspberry Pi Foundation.

   kernel configuration fragment
      File with a few kernel options (``CONFIG_...=y``) applied on top of the
      default kernel configuration. Yours is
      ``br2-external/board/upm-rpi4/linux.fragment``.

   device tree
      Description of the hardware of the board (memory, buses, devices) that
      the :term:`kernel` reads at boot, because it cannot discover them by
      itself. See :term:`DTB`.

   firmware
      Software stored with or loaded into a device so that the hardware can
      work. The Raspberry Pi needs its boot firmware on the boot partition,
      and the Wi-Fi chip needs its own firmware file.

   root filesystem
      The tree of folders that starts at ``/`` on the :term:`target`:
      programs, libraries and configuration files. Buildroot builds it in
      ``output/target/`` and puts it in the second partition of the card.

   rootfs overlay
      A folder whose files Buildroot copies, with the same paths, into the
      :term:`root filesystem`. Yours is
      ``br2-external/board/upm-rpi4/rootfs-overlay/``.

   prompt
      The text the terminal shows when it waits for a command, such as
      ``ubuntu@rpi-vm:~$``. It ends in ``$`` for a normal user and in ``#``
      for ``root``.

   repository
      A folder whose history git keeps. Your course repository is on GitHub
      and cloned on the :term:`host PC`.

   clone
      A copy of a :term:`repository` on your computer, made with
      ``git clone``.

   commit
      A saved version of the :term:`repository`, with its author, date and a
      message. Made with ``git commit``.

   tag
      A name given to a :term:`commit`, such as ``lab2``. Each lab ends with
      a tag.

   submodule
      A :term:`repository` inside another one, fixed at one :term:`commit`.
      In your repository, ``buildroot/`` is a submodule pinned to Buildroot
      2025.02.20.

   SSH key
      A pair of files that identifies you without a password: the private key
      stays on your computer, the public key (``.pub``) is given to the other
      side (GitHub, the Raspberry Pi). Made with ``ssh-keygen``.

   reStructuredText
      A plain-text format with simple marks for titles, lists, code and
      tables. Files end in ``.rst``. This documentation, your lab log, your
      report and your slides are written in it.

   Sphinx
      The tool that builds HTML and PDF documents from
      :term:`reStructuredText` files. Used for this documentation and for the
      lab log, the report and the slides of your repository.

   Doxygen
      A tool that builds the documentation of a program from special comments
      in its code (``/** ... */``). Your repository uses it for ``src/``.

   static analysis
      Checking a program by reading its code, without running it, to find
      mistakes such as reading out of an array. cppcheck is a static analyser
      for C and C++.
