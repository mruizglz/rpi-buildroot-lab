.. image:: rpi/media/image1.jpeg




|image1|\ Embedded Linux Systems: Using Buildroot for building Embedded
Linux Systems on Raspberry Pi 4 Model B by Mariano Ruiz is licensed
under a `Creative Commons Attribution-ShareAlike 4.0 International
License <http://creativecommons.org/licenses/by-sa/4.0/>`__.

.. |image1| image:: rpi/media/image2.png
   :width: 0.91667in
   :height: 0.32292in


.. _ch-buildroot:

Embedded Linux With RPI
=======================


Document Overview
-----------------

This document describes the steps to develop an embedded Linux-based
system using the Raspberry PI board. The document has been specifically
written to use a Raspberry Pi 4 Model B, based on the Broadcom BCM2711
processor (four :term:`ARM` Cortex-A72 cores). All the software elements used have a :term:`GPL` license.

.. note:: 
   The time necessary to  complete all the tutorial steps is approximately 8 hours.    

Read all the instructions carefully before executing the practical part;
Otherwise, you will find errors, which are probably unpredicted. In
parallel, you need to review the slides available at the Moodle site or
at [RD1]

.. important::

   **Your host PC.** In the laboratory you work on Ubuntu 24.04 :term:`LTS`, in one
   of two ways:

   - **Ubuntu installed on the lab PC.** You start the PC in Ubuntu and work
     directly on it.
   - **An Ubuntu virtual machine.** The lab PC runs another operating
     system, and Ubuntu runs inside it in VMware Workstation Player.

   The commands are the same in both cases. In this document, *the host PC*
   means the Ubuntu system you work on, physical or virtual. Where a step is
   different in the virtual machine, the text says so.


References
----------

1. Embedded Linux system development. `Slides <https://moodle.upm.es/titulaciones/oficiales/course/view.php?id=1969>`_

2. https://bootlin.com/training/embedded-linux/

3. Mastering Embedded Linux Programming - Second Edition. Packt.
   https://www.packtpub.com/product/mastering-embedded-linux-programming-second-edition/9781787283282

4. Raspberry Pi documentation. `Raspberry Pi hardware <https://www.raspberrypi.com/documentation/computers/raspberry-pi.html>`_
   and `config.txt <https://www.raspberrypi.com/documentation/computers/config_txt.html>`_.

5. The Buildroot user manual. https://buildroot.org/downloads/manual/manual.html

6. Bootlin. *Buildroot system development training*: slides and practical labs,
   freely available. https://bootlin.com/doc/training/buildroot/buildroot-slides.pdf

7. Buildroot support for the Raspberry Pi (``board/raspberrypi/readme.txt``, version
   2025.02.20).
   https://gitlab.com/buildroot.org/buildroot/-/blob/2025.02.20/board/raspberrypi/readme.txt

8. Raspberry Pi documentation. `The Linux kernel <https://www.raspberrypi.com/documentation/computers/linux_kernel.html>`_.

.. note::

   The links to the Buildroot user manual in this chapter go to the online
   manual of the latest Buildroot release. The sections linked are the same
   in Buildroot 2025.02.

Building Linux using buildroot
------------------------------

Elements needed for the execution of these LABS
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In order to execute this lab properly, you need the following elements:

1. A :term:`host PC` with Ubuntu 24.04 LTS and all the software packages
   installed: the lab PC with Ubuntu, or the Ubuntu virtual machine
   available on the Desktop of the lab PC. The virtual machine runs in
   VMware Workstation Player 17.6.1 or above, already installed on the lab
   PC. To prepare your own virtual machine, for example on your laptop,
   follow :doc:`virtualmachine`.

2. Your git :term:`repository` for the course, cloned on the host PC in
   ``~/Documents/rpi``.

3. A Raspberry Pi, accessories and a :term:`USB` cable are available at the
   laboratory.

4. Basic knowledge of Linux commands.

.. _sec-start-vm:

Starting Ubuntu
---------------

- **Ubuntu on the lab PC:** start the PC, choose Ubuntu if a boot menu
  appears, and log in with the user given by your instructor.
- **Ubuntu virtual machine:** start VMware Player and open the RPI virtual
  machine. Wait until the welcome screen is displayed (see
  :numref:`vmplayer` and :numref:`vmplayer-ubuntu`) and log in as the
  “\ *ubuntu*” user with the password “ubuntu”.

.. figure:: rpi/media/image4.png
   :name: vmplayer
   :width: 10cm
   :height: 8cm
   :align: center

   Main screen of VMware player with some :term:`VM` available to be executed
    
    
.. figure:: rpi/media/image5.png
   :name: vmplayer-ubuntu
   :width: 15cm
   :height: 10cm
   :align: center
   
   Ubuntu Virtual Machine login screen.

Open a terminal: right-click in a folder window and select “Open in
Terminal”, or run the Terminal application from the Dash, as shown in
:numref:`terminal` (if “Open in Terminal” is not available, search how to
install it in Ubuntu).

.. figure:: rpi/media/openaterminal.png
   :name: terminal
   :width: 4.20139in
   :height: 2.0in
   :align: center

   Terminal application


.. important::
    
    For this course, you will need to become familiar with the Linux Terminal use. On the Moodle site of this course, you can find a cheat sheet with the basic Linux commands. 

.. tip::
    
    In a Linux terminal, the “TAB” key helps you to  autocomplete the commands, folders, and file names. 

.. _sec-configure-git:

Configuring Buildroot for RPI4
------------------------------

:term:`Buildroot` is a tool that generates an embedded Linux system on your PC; that
system is then installed on the :term:`target`, the Raspberry Pi. You do not download
Buildroot: it is already in the git repository you cloned at the start of the
course, together with a starting configuration for the Raspberry Pi 4. Every
change you make to the configuration is saved in the repository, so you can
see what you changed, go back to any earlier version, and rebuild exactly the
same image later.

Configuring Buildroot always follows the same three steps:

1. Change the configuration with ``make menuconfig``.
2. Save it in your repository with ``make savedefconfig``.
3. Review it with ``git diff`` and save it with ``git commit``.

:numref:`repo-folders` lists the folders of your repository used in this lab.
The ``README.md`` file of the repository describes all of them.

.. list-table:: Folders of your repository used in this lab
   :name: repo-folders
   :header-rows: 1
   :widths: 4 6

   * - Folder or file
     - Contents
   * - ``buildroot/``
     - Buildroot 2025.02.20, the Long Term Support release used in this
       course. It is a git :term:`submodule`: a fixed version of another repository
       inside yours. **Never edit it.**
   * - ``br2-external/``
     - Your Buildroot customisation. Buildroot calls a folder like this a
       *BR2_EXTERNAL tree*
   * - ``br2-external/configs/upm_rpi4_defconfig``
     - Your Buildroot configuration: only the options that differ from the
       Buildroot defaults
   * - ``br2-external/board/upm-rpi4/``
     - Files for your board: ``config.txt`` for the boot partition,
       ``post-build.sh``, and ``rootfs-overlay/`` (files copied as they are
       into the :term:`root filesystem`)
   * - ``output/``
     - Created by Buildroot. It is **not** saved in git: it can always be
       rebuilt from what is in git

Check your repository
^^^^^^^^^^^^^^^^^^^^^

In the terminal, go to the folder of your repository. Replace
``<repository>`` with its name:

.. code-block:: bash

    $ cd ~/Documents/rpi/<repository>
    $ git submodule status
     2f9129e7909bff6d78ae8cfda3d0e73503dfcac6 buildroot (2025.02.20)

The line must show ``buildroot (2025.02.20)``. If it starts with ``-``,
Buildroot has not been downloaded yet. Download it with:

.. code-block:: bash

    $ git submodule update --init

Load the starting configuration (only once)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

From the folder of your repository, run:

.. code-block:: bash

    $ make -C buildroot O=$PWD/output BR2_EXTERNAL=$PWD/br2-external upm_rpi4_defconfig

:numref:`defconfig-command` explains each part of the command.

.. list-table:: Parts of the command that loads the configuration
   :name: defconfig-command
   :header-rows: 1
   :widths: 4 6

   * - Part
     - Meaning
   * - ``make -C buildroot``
     - Run Buildroot, which is in the ``buildroot`` folder
   * - ``O=$PWD/output``
     - Put everything Buildroot generates in the ``output`` folder.
       ``$PWD`` is the current folder (your repository). Without it, the
       folder would be created inside ``buildroot/``
   * - ``BR2_EXTERNAL=$PWD/br2-external``
     - Your configurations, board files and packages are in ``br2-external``
   * - ``upm_rpi4_defconfig``
     - Load the configuration ``br2-external/configs/upm_rpi4_defconfig``

The command creates the ``output`` folder with a ``.config`` file and a
``Makefile`` that remembers these options. From now on, you work inside
``output`` and run ``make`` without options.

.. note::

   You only need this command again if you delete the ``output`` folder.

.. seealso::

   Buildroot user manual:

   - `Building out-of-tree <https://buildroot.org/downloads/manual/manual.html#_building_out_of_tree>`__: the ``O=`` option and the ``output`` folder
   - `Keeping customizations outside of Buildroot <https://buildroot.org/downloads/manual/manual.html#outside-br-custom>`__: the ``BR2_EXTERNAL`` tree
   - `Recommended directory structure <https://buildroot.org/downloads/manual/manual.html#customize-dir-structure>`__
   - `Quick guide to storing your project-specific customizations <https://buildroot.org/downloads/manual/manual.html#_quick_guide_to_storing_your_project_specific_customizations>`__

Configure Buildroot
^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

    $ cd output
    $ make menuconfig

In some seconds, you will see a window similar to :numref:`buildrootsetup`.
Move through the menus with the arrow keys, select an option with the space
bar, and open a menu or a text field with Enter.

.. figure:: rpi/media/image10.png
   :name: buildrootsetup
   :width: 6.69375in
   :height: 3.20208in
   :align: center

   Buildroot setup screen.

The starting configuration already sets the processor (Cortex-A72, 64 bits),
the :term:`toolchain`, the Raspberry Pi :term:`kernel`, the :term:`firmware`, the filesystem type and
the host utilities. Change the options in :numref:`options-to-change` and
leave the rest with their values.

.. list-table:: Options to change in the starting configuration
   :name: options-to-change
   :header-rows: 1
   :widths: 3 4 4

   * - Menu
     - Option
     - Value
   * - Toolchain
     - Build cross gdb for the host
     - Yes. Then, below it, *Add Python support*: yes
   * - System configuration
     - System hostname
     - ``buildroot``
   * - System configuration
     - System banner
     - ``Linux RPI 4``
   * - System configuration
     - /dev management
     - Dynamic using devtmpfs + mdev
   * - System configuration
     - Root password
     - ``rpi``
   * - Target packages → Debugging, profiling and benchmark
     - gdb
     - Yes, with *gdbserver* and *full debugger*
   * - Target packages → Interpreter languages and scripting
     - python3
     - Yes
   * - Target packages → Networking applications
     - openssh
     - Yes
   * - Filesystem images → ext2/3/4 root filesystem
     - exact size
     - ``400M``

.. tip::

   To find an option, press ``/`` in ``make menuconfig`` and type part of
   its name, for example ``GDB``. The result shows the menu where it is.

.. warning::

   Some options in the starting configuration point to files of your
   repository. Their values begin with ``$(BR2_EXTERNAL_UPM_RPI_PATH)``,
   which is the path of your ``br2-external`` folder. **Do not change
   them**:

   - *Custom scripts to run before creating filesystem images* runs two
     scripts: the Raspberry Pi one from Buildroot, and
     ``br2-external/board/upm-rpi4/post-build.sh`` from your repository.
   - *Path to a file stored as boot/config.txt* is
     ``br2-external/board/upm-rpi4/config.txt``. To change ``config.txt``,
     edit that file and :term:`commit` it.

   If you point these options to files inside ``buildroot/``, your changes
   to those files are not saved in your repository.

Exit saving the changes (File → Quit). The changes are now in
``output/.config``, which is **not** in git.

.. important::

   The Buildroot configuration is an iterative process: you will come back
   to ``make menuconfig`` in every lab. Each time, save and commit the
   configuration as explained below.

.. seealso::

   Buildroot user manual:

   - `Buildroot configuration <https://buildroot.org/downloads/manual/manual.html#configure>`__: ``make menuconfig`` and the other configuration tools
   - `Cross-compilation toolchain <https://buildroot.org/downloads/manual/manual.html#_cross_compilation_toolchain>`__: internal and external toolchains
   - `Internal toolchain backend <https://buildroot.org/downloads/manual/manual.html#internal-toolchain-backend>`__: the toolchain built by Buildroot, used in this course
   - `/dev management <https://buildroot.org/downloads/manual/manual.html#_dev_management>`__: devtmpfs, mdev, eudev
   - `init system <https://buildroot.org/downloads/manual/manual.html#init-system>`__: BusyBox init, used in this course

Save the configuration in your repository
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Still inside ``output``, run:

.. code-block:: bash

    $ make savedefconfig

``output/.config`` lists every Buildroot option, several thousand lines.
``make savedefconfig`` writes only the options that differ from the Buildroot
defaults into the file the configuration was loaded from,
``br2-external/configs/upm_rpi4_defconfig``. That short file is the one you
keep in git.

.. important::

   Run ``make savedefconfig`` every time you leave ``make menuconfig``. If
   you forget, your change exists only in ``output/.config``: it is not in
   your repository, and it is lost when ``output`` is deleted.
   :numref:`fig-config-loop` summarises the loop.

Now go back to the folder of your repository and review your changes.
``git diff`` shows one line for each option you changed: ``+`` is a new value
and ``-`` is the value you replaced (press ``q`` to exit):

.. code-block:: bash

    $ cd ..
    $ git diff

.. code-block:: diff

    -BR2_TARGET_GENERIC_HOSTNAME="upm-rpi"
    +BR2_TARGET_GENERIC_ISSUE="Linux RPI 4"
    +BR2_ROOTFS_DEVICE_CREATION_DYNAMIC_MDEV=y
    +BR2_TARGET_GENERIC_ROOT_PASSWD="rpi"
    +BR2_PACKAGE_GDB=y
    +BR2_PACKAGE_GDB_SERVER=y
    ...
    -BR2_TARGET_ROOTFS_EXT2_SIZE="120M"
    +BR2_TARGET_ROOTFS_EXT2_SIZE="400M"

``BR2_TARGET_GENERIC_HOSTNAME`` disappears because ``buildroot`` is the
default value, and the :term:`defconfig` only keeps values that differ from the
defaults.

If a line shows a change you did not intend, go back to ``output``, run
``make menuconfig`` and ``make savedefconfig`` again, and fix it. When the
changes are right, save them in a commit and upload it to GitHub:

.. code-block:: bash

    $ git add br2-external
    $ git commit -m "lab2: Buildroot configuration for the Raspberry Pi 4"
    $ git push

.. warning::

   The configuration file is saved in your repository, and so is the root
   password. Use only the lab password ``rpi`` there, never a password you
   use anywhere else.

.. tip::

   Make one change, save it, review it, commit it. Small commits with clear
   messages are easier to review, and you can undo one of them without
   losing the others.

.. seealso::

   Buildroot user manual:

   - `Storing the Buildroot configuration <https://buildroot.org/downloads/manual/manual.html#customize-store-buildroot-config>`__: ``make savedefconfig`` and ``BR2_DEFCONFIG``

.. important::

   Never edit files inside ``buildroot/`` or ``output/``. Changes in
   ``buildroot/`` are not part of your repository, and ``output/`` is
   deleted and rebuilt. Everything you change goes in ``br2-external/``,
   ``src/``, ``docs/`` or ``slides/``, and is saved with a commit.


.. _sec-compiling:

Compiling buildroot
-------------------

In the terminal, inside the ``output`` folder of your repository, execute
the following command (:numref:`buildbuildroot`):

.. code-block:: bash
   :caption: Build Buildroot
   :name: buildbuildroot

    $ cd ~/Documents/rpi/<repository>/output
    $ make

If everything is correct, you will see a final window similar to the one
represented in :numref:`buildrootok`.

.. warning::

    In this step, Buildroot connects to the internet to download the source
    code of every package, and then compiles all of them. Depending on your
    internet connection, on the configuration and on the number of
    processors of the host PC, this step can take up to **two
    hours**. If there are errors in the configuration, you can get errors in
    this phase: check your configuration.

.. note::

    ``make`` already uses all the processors of the host PC. To see how many
    it has, run ``nproc``. In the virtual machine, if it shows 1 or 2, shut
    the virtual machine down and increase *Processors* in VMware (*VM
    Settings → Hardware → Processors*): the build is much faster.

.. note::

    The ``buildroot/dl`` folder keeps every package downloaded from the
    internet, so later builds do not download them again. git ignores this
    folder.

.. warning::

   If the build fails, these actions can help. Your configuration is safe in
   ``br2-external/configs/upm_rpi4_defconfig`` if you saved and committed it.

   .. list-table:: Actions when the build fails
      :header-rows: 1

      * - Command
        - Effect
      * - ``make clean`` (inside ``output``)
        - Deletes everything that was built; then run ``make`` to build again
      * - ``rm -rf output`` (from the folder of your repository)
        - Deletes the ``output`` folder completely. Then load the starting
          configuration again (:ref:`sec-configure-git`) and run ``make``

   Do not use ``make distclean``: it also deletes all the downloads in
   ``buildroot/dl``.

.. figure:: rpi/media/buildrootok.png
   :width: 6.68125in
   :height: 4.46389in
   :name: buildrootok
   :align: center

   Successful compilation and installation of Buildroot

**Buildroot** has generated some folders with different files and
subfolders containing the tools for generating your Embedded Linux
System. The next paragraph explains the main outputs obtained.

.. seealso::

   Buildroot user manual:

   - `'make' tips <https://buildroot.org/downloads/manual/manual.html#make-tips>`__: useful targets: ``make help``, ``make <package>-rebuild``, ``make clean``...
   - `Location of downloaded packages <https://buildroot.org/downloads/manual/manual.html#download-location>`__: the ``dl`` folder and ``BR2_DL_DIR``
   - `Speeding up the build <https://buildroot.org/downloads/manual/manual.html#faq-speeding-up-build>`__
   - `Top-level parallel build <https://buildroot.org/downloads/manual/manual.html#top-level-parallel-build>`__
   - `Understanding when a full rebuild is necessary <https://buildroot.org/downloads/manual/manual.html#full-rebuild>`__
   - `Understanding how to rebuild packages <https://buildroot.org/downloads/manual/manual.html#rebuild-pkg>`__

Buildroot Output.
-----------------

The main output files of the execution of the previous steps can be
located in the folder ``output/images``. :numref:`operations` summarizes the use of
**Buildroot**. Buildroot generates a bootloader, a kernel image, and a
file system.

.. figure:: rpi/media/buildroot.png
   :alt: Buildroot tool basic operation
   :width: 5.98081in
   :height: 2.5in
   :name: operations
   :align: center

   Schematic representation of the Buildroot tool. Buildroot generates the root file system, the kernel image, the bootloader, and
   the toolchain. Figure copied from “Bootlin” training materials
   (`https://bootlin.com/training/ <https://bootlin.com/training/>`__)

In our specific case, the folder content is shown in :numref:`outbuidlroot`

.. figure:: rpi/media/buildimages.png
   :width: 5.98081in
   :height: 4.0in
   :name: outbuidlroot
   :align: center

   The images folder contains the binary files for our embedded system.

Write the `sdcard.img` file to your microSD card from the **output** folder.
`sdcard.img` already contains the partition table and both partitions, so the
card does not need to be formatted first, and writing it again replaces
everything that was on the card.

1. Insert the card and find its device name. In the virtual machine, the
   card reader must be connected to the virtual machine, not to the lab PC:
   use the *Removable Devices* menu of VMware and connect the reader.
   Compare the list before and after inserting the card: the card is the
   new disk whose size matches your card (for example `sdb`, 29.7G).

   .. code-block:: bash

      $ lsblk

2. Unmount every partition of the card that Ubuntu mounted automatically
   (`sdb1`, `sdb2`, ...):

   .. code-block:: bash

      $ sudo umount /dev/sd<x>?*

3. Write the image and wait until the command returns:

   .. code-block:: bash

      $ sudo dd if=./images/sdcard.img of=/dev/sd<x> bs=4M status=progress conv=fsync

.. warning::
   `<x>` is the letter Linux gives to your microSD card. Check it with
   `lsblk` every time: the card is the disk that appears when you insert it
   and whose size matches the card. **Never** write to the disk where Ubuntu
   is installed (the one with partitions mounted on `/` or `/boot`):
   `dd` would erase it. In the virtual machine this is `/dev/sda`; on the lab
   PC it is usually `/dev/sda` or `/dev/nvme0n1`, so on the lab PC the card
   can also be `/dev/sdb` or later. If the PC has a built-in card reader,
   the card can appear as `/dev/mmcblk0`, with partitions `mmcblk0p1` and
   `mmcblk0p2`: use that name instead of `/dev/sd<x>`.

.. seealso::

    `gparted` shows the two partitions written on the card (:term:`FAT32` boot and ext4 root filesystem).

.. _sec-booting:

Booting the Raspberry Pi.
-------------------------

:numref:`rpi4b` displays a Raspberry Pi. The description of this card, its
functionalities, interfaces, and connectors are explained in the ref
[RD2]. The fundamental connection requires:

a) To connect a USB to :term:`RS232` adapter (provided) to the raspberry-pi
   expansion header (see  :numref:`conn`, and :numref:`fdti`). This adapter provides the
   serial line interface as a console in the Linux host operating
   system.

b) To connect the power supply to the USB-C connector (5 V, 3 A). The
   Raspberry Pi 4 has no micro-USB power input.

c) To connect the Ethernet cable to the RJ45 port if it is available
   (at home, not the case of UPM's Lab).

.. figure:: rpi/media/rpi4b.png
   :width: 7.0cm
   :height: 5.0cm
   :name: rpi4b
   :align: center
   
   RaspBerry-Pi 4 Model B hardware with main elements identified


.. figure:: rpi/media/rpiconnector.png
   :width: 5.0cm
   :height: 10.0cm
   :name: conn
   :align: center

   Raspberry-PI 4 header terminal identification.

.. figure:: rpi/media/fdticable.png
   :width: 5cm
   :height: 10.0cm
   :align: center
   :name: fdti
   
   Identification of the terminals in the USB-RS232 adapter
   
The data lines are crossed: the adapter transmits (TXD, orange) to the
receive pin of the Raspberry Pi (RXD), and receives (RXD, yellow) from its
transmit pin (TXD). Never connect pins 2 or 4 of the header (5 V) to the
adapter.

.. list-table:: FTDI Terminals
    :widths: 25 25
    :header-rows: 1
    :align: center
    
    * - RPI connector
      - FTDI Terminal
    * - RXD UART (GPIO15) Pin 10
      - Terminal 4, TXD (Orange)
    * - TXD UART (GPIO14) Pin 8
      - Terminal 5, RXD (Yellow)
    * - Ground (GND) Pin 6
      - Terminal 1, GND (Black)




The booting process of the Raspberry Pi `BCM2711 <https://www.raspberrypi.com/documentation/computers/processors.html#bcm2711>`_ processor is depicted
in :numref:`RPIBoot`. Take into account that this System On Chip (:term:`SoC`), the
BCM2711, contains two different processors: a :term:`GPU` and an ARM
:term:`CPU`. The GPU starts first and runs closed Broadcom firmware, whose source
code is not available:

1. A boot :term:`ROM` inside the BCM2711 loads the bootloader stored in the :term:`SPI`
   EEPROM of the board. (The Raspberry Pi 3 used *bootcode.bin* on the :term:`SD`
   card instead; the Raspberry Pi 4 does not use that file.)

2. The EEPROM bootloader finds the FAT boot partition of the microSD card
   and loads the GPU firmware, *start4.elf* together with *fixup4.dat*.

3. *start4.elf* reads `config.txt`, loads the kernel (`Image`), the device
   tree (`bcm2711-rpi-4-b.dtb`) and `cmdline.txt`, and then starts the ARM
   cores, which run the Linux kernel (or another binary such as the U-Boot
   bootloader).



.. figure:: rpi/media/bcm2711boting.png
   :alt: RPI booting process
   :width: 4.90093in
   :height: 4.28723in
   :name: RPIBoot
   :align: center

   Booting process for BCM2711 processor in the raspberry-pi.

The config.txt file contains essential information to boot the Linux :term:`OS`
and perform the configuration of different hardware elements (look at
the official `config.txt documentation <https://www.raspberrypi.com/documentation/computers/config_txt.html>`_
and check the meaning of the different configuration parameters). Verify the content of the config.txt file
generated by buildroot and complete it as depicted below ( :numref:`aa` ).


.. code-block:: bash
    :caption: config.txt file
    :name: aa
   
    # Please note that this is only a sample, we recommend you to change it to fit
    # your needs.# You should override this file using BR2_PACKAGE_RPI_FIRMWARE_CONFIG_FILE.
    # See http://buildroot.org/manual.html#rootfs-custom
    # and http://elinux.org/RPiconfig for a description of config.txt syntax
    
    start_file=start4.elf
    fixup_file=fixup4.dat
    
    kernel=Image
    
    # To use an external initramfs file
    #initramfs rootfs.cpio.gz
    # Disable overscan assuming the display supports displaying the full resolution
    # If the text shown on the screen disappears off the edge, comment this out
    
    disable_overscan=1
    
    # How much memory in MB to assign to the GPU on Pi models having
    # 256, 512 or 1024 MB total memory
    gpu_mem_256=100
    gpu_mem_512=100
    gpu_mem_1024=100
    
    # Enable UART0 for serial console on ttyAMA0
    dtoverlay=miniuart-bt
    
    # enable 64bits support
    arm_64bit=1
    
    # enable autoprobing of Bluetooth driver without need of hciattach/btattach
    dtparam=krnbt=on	


In this example, once the ARM is released from reset, it executes the
Image application. This binary application is the Linux Kernel in Image
format. The parameters passed to the application specified in the
`kernel=<….>` are detailed in the `cmdline.txt` file. For instance, by
default, Buildroot generates this one (:numref:`cmdline`):


.. code-block:: bash
    :caption: cmdline.txt file
    :name: cmdline
    
    root=/dev/mmcblk0p2 rootwait console=tty1 console=ttyAMA0,115200

In the virtual machine, first connect the USB-RS232 adapter to the virtual
machine with the *Removable Devices* menu of VMware; otherwise it stays
connected to the lab PC and Ubuntu does not see it.

The serial console is opened with **PuTTY**, a terminal program for serial
lines and :term:`SSH`. If it is not installed on the host PC, install it:

.. code-block:: bash

   $ sudo apt install putty

To open the serial port without ``sudo``, your user must belong to the
``dialout`` group. Do this once on the host PC, then log out and log in
again:

.. code-block:: bash

   $ sudo usermod -aG dialout $USER

Find the name of the serial port. Connect the USB-RS232 adapter and run:

.. code-block:: bash

   $ sudo dmesg | tail
   ...
   usb 1-1: FTDI USB Serial Device converter now attached to ttyUSB0

The adapter is usually ``/dev/ttyUSB0``. You can also list the serial
ports with ``ls /dev/ttyUSB*``.

Open PuTTY from the list of applications, or from a terminal with
``putty &``, and configure it as shown in :numref:`putty`:

.. list-table:: PuTTY configuration for the serial console
   :name: putty-settings
   :header-rows: 1
   :widths: 4 6

   * - Setting
     - Value
   * - *Session → Connection type*
     - **Serial**
   * - *Session → Serial line*
     - ``/dev/ttyUSB0`` (the name you found with ``dmesg``)
   * - *Session → Speed*
     - **115200**
   * - *Connection → Serial → Data bits / Stop bits / Parity*
     - 8 / 1 / None
   * - *Connection → Serial → Flow control*
     - **None**. With the default value, XON/XOFF, some keys may not work

.. tip::

   To avoid typing the configuration every time, write a name in *Saved
   Sessions* (for example ``rpi-serial``) and press **Save**. Next time,
   select it and press **Load**.

.. figure:: rpi/media/image19.png
   :alt: Putty serial line
   :width: 4.90093in
   :height: 4.28723in
   :name: putty
   :align: center

   PuTTY configured for the serial console.

Press **Open**. A black window opens: it is the console of the Raspberry Pi.
**Apply the power to the Raspberry PI.** After a few seconds, you will see a
lot of messages displayed on the
terminal. Linux kernel is booting, and the operating system is running
its configuration and initial daemons. If the system boots correctly,
you will see an output like the one represented in :numref:`linuxboot`. Introduce
the username *root* (password in case you have configured it), and the Linux shell will be available for you.

.. figure:: rpi/media/image20.png
   :width: 6.69514in
   :height: 2.58472in
   :name: linuxboot
   :align: center
   
   Linux Running in the RaspBerry Pi

.. tip::

    **[DHCP Server]:** The :term:`DHCP` server providing the :term:`IP` address  to the RPI should be active in your network. In the UPM ETSIST labs, there is no cabled network, only WIFI. If you are using the RPI at home, the DHCP server is running in your router. The method used to assing IP addresses is different from one manufactures to others. If you want to know the IP address assigned, you have two options: use a serial cable connected to the RPI (`ip addr` command) or check the router status web page and display the table of the DHCP clients connected. Looking for the :term:`MAC` in the list, you will obtain the IP address.         


.. seealso::

   - Raspberry Pi documentation: `config.txt <https://www.raspberrypi.com/documentation/computers/config_txt.html>`__,
     the file the firmware reads at boot.
   - Buildroot support for the Raspberry Pi:
     `board/raspberrypi/readme.txt <https://gitlab.com/buildroot.org/buildroot/-/blob/2025.02.20/board/raspberrypi/readme.txt>`__,
     how the image is built and written.

Check the version of your image
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Once logged in, check which version of your repository the image was built
from:

.. code-block:: bash

    # cat /etc/upm-build-info
    UPM_BUILD=lab1-1-g1a2b3c4
    BUILDROOT=2025.02.20
    DATE=2026-02-16T10:42Z

The ``post-build.sh`` script of your repository writes this file during the
build. ``lab1-1-g1a2b3c4`` means: one commit after the :term:`tag` ``lab1``, commit
``1a2b3c4``. If it ends in ``-dirty``, the image was built with changes that
were not committed. :numref:`fig-traceability` explains how to go back from
an image to its commit.

When the lab works, mark that commit with the lab tag and upload it, from the
folder of your repository on the PC:

.. code-block:: bash

    $ git tag lab2
    $ git push origin lab2

Connecting the RPI to the cabled ethernet network
-------------------------------------------------

Inspecting the configuration of the network interface
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Inspect the content of `/etc/network/interfaces` and `/etc/init.d/S40network`.
The `interfaces` file comes from your repository: it is
``br2-external/board/upm-rpi4/rootfs-overlay/etc/network/interfaces``. Every
file in ``rootfs-overlay/`` is copied, with the same path, into the root
filesystem of the image. You will see this content:

.. code-block:: bash

   # Network interfaces. This file is copied to /etc/network/interfaces.
   auto lo
   iface lo inet loopback

   auto eth0
   iface eth0 inet dhcp

   # Lab 3: Wi-Fi. Uncomment after enabling wpa_supplicant and the firmware,
   # and creating etc/wpa_supplicant.conf from the .example file.
   #auto wlan0
   ...

This configuration activates the use of eth0 with DHCP support. Test the
connectivity, trying to connect to another computer in the laboratory.
Use the ping command.


.. note::

    **[Help]:** If you run the ping command in the Raspberry   trying to connect with a computer in the laboratory, you      probably obtain a connection timeout. Consider that   computers running Windows could have the firewall activated. You can also try to run the ping from your host PC. In this case, the RPI does not have a  firewall running, and the connection should be successful.   

.. admonition:: Question

    What is the MAC address of your RPI interface? Use the `dmesg` command to see the kernel boot parameters and identify the method used to get the MAC address from the hardware. 


.. seealso::

   Buildroot user manual:

   - `Customizing the generated target filesystem <https://buildroot.org/downloads/manual/manual.html#rootfs-custom>`__: root filesystem overlays and post-build scripts

Adding WIFI support 
-------------------

Adding mdev support to Embedded Linux
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


The Wi-Fi chip needs its firmware loaded when the driver starts, and
`mdev` does that. Because the System Configuration selects
**/dev management: Dynamic using devtmpfs + mdev**, Buildroot already
installs the two files that `mdev` needs. You do not need to copy them.
Check that they are in the target filesystem, from the folder of your
repository:

.. code-block:: bash

   $ ls output/target/etc/init.d/S10mdev output/target/etc/mdev.conf

.. note::

    [mdev] mdev provides a method to add or remove hotplug devices in Linux.  


Adding the Broadcom firmware support for Wireless hardware
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The hardware element included in the RPI-4 for the Wireless
communication is implemented with the BCM43438 chip. It is needed to
include the software packages with the firmware’s chip and the wireless
utilities.

1. Inside ``output``, execute ``make menuconfig``. Navigate to “Target Packages->Hardware
   Handling->Firmware-> brcmfmac-sdio-firmware-rpi” and select the
   “brcmfmac-sdio-firmware-rpi-wifi”.

2. Before compiling Buildroot we need to add more software supporting
   the configuration of the WIFI.

   a. Navigate to “Target Packages->Networking Applications” and select

      -  “ifupdown scripts”

      -  “iw”

      -  “wireless-regdb”

      -  “wpa_supplicant”

         1. “Enable EAP”

         2. “Enable WPS”

         3. “Install wpa_cli binary”

         4. “Install wpa_client shared library”

         5. “Install wpa_passphrase binary”

      Do not select “crda” or “wireless tools”: since Linux 4.15 the kernel
      reads the regulatory database (`wireless-regdb`) itself, and `iw`
      replaces the old `iwconfig` command.

   b. Exit saving the changes, run ``make savedefconfig``, review the
      changes with ``git diff`` and commit them.

c. Enable the ``wlan0`` interface. Edit
   ``br2-external/board/upm-rpi4/rootfs-overlay/etc/network/interfaces``
   and remove the ``#`` at the start of the ``wlan0`` lines (highlighted):

.. code-block:: bash
   :emphasize-lines: 10,11,12,13

   # Network interfaces. This file is copied to /etc/network/interfaces.
   auto lo
   iface lo inet loopback

   auto eth0
   iface eth0 inet dhcp

   # Lab 3: Wi-Fi. Uncomment after enabling wpa_supplicant and the firmware,
   # and creating etc/wpa_supplicant.conf from the .example file.
   auto wlan0
   iface wlan0 inet dhcp
   	pre-up wpa_supplicant -B -iwlan0 -c/etc/wpa_supplicant.conf
   	post-down killall -q wpa_supplicant

d. Create the Wi-Fi configuration file. From the folder of your repository,
   copy ``wpa_supplicant.conf.example`` to ``wpa_supplicant.conf``:

   .. code-block:: bash

      $ cd br2-external/board/upm-rpi4/rootfs-overlay/etc
      $ cp wpa_supplicant.conf.example wpa_supplicant.conf

   Edit ``wpa_supplicant.conf`` with the network values (ask the professors
   for the :term:`SSID` and the password). You can define as many Wi-Fi networks as
   you want, one ``network`` block each:

.. code-block:: bash

   ctrl_interface=/var/run/wpa_supplicant
   ap_scan=1

   network={
       ssid="SSID"
       key_mgmt=WPA-PSK
       psk="PASSWORD"
       priority=9
   }

.. warning::

   ``wpa_supplicant.conf`` contains the Wi-Fi password, so it is in the
   ``.gitignore`` file of your repository and git never saves it. Check it:
   ``git status`` must not list it. Commit only the change to
   ``interfaces``.

3. Inside ``output``, run ``make`` and write the new image to the microSD card. Boot the
   Raspberry and check that you can connect to the wireless network.
   
   
Customizing the Linux kernel
----------------------------

This section is the last part of Lab 3.

Kernel configuration
^^^^^^^^^^^^^^^^^^^^

The kernel has its own configuration, separate from the Buildroot
configuration. Buildroot builds it by merging two files:

- ``bcm2711_defconfig``, the configuration of the Raspberry Pi 4 in the
  kernel source.
- ``br2-external/board/upm-rpi4/linux.fragment``, a short file in your
  repository with **only your changes**, one option per line.

``make linux-menuconfig`` does **not** write ``linux.fragment``: it only
changes the temporary kernel configuration,
``output/build/linux-custom/.config``. That file is not in git, and Buildroot
replaces it with the merge of ``bcm2711_defconfig`` and ``linux.fragment``
every time the fragment changes or ``output`` is deleted. **You write**
``linux.fragment`` **by hand**, with the help of ``make linux-diff-config``.
:numref:`fig-kernel-fragment` summarises the workflow.

.. note::

   Buildroot also has ``make linux-update-config``, but it does not work when
   a configuration fragment is used: it stops with *Unable to perform
   linux-update-config when fragment files are set*.

All the commands below are run inside ``output``.

1. **Explore and change the kernel configuration:**

   .. code-block:: bash

      $ make linux-menuconfig

   Using the different menus you can configure specific kernel features, add
   support for specific device drivers and multiple additional
   functionalities. To see the name of an option, move to it and press
   ``?``: the help shows, for example, ``Symbol: I2C_CHARDEV``. Press ``/``
   to search for an option by name. Exit saving the changes.

2. **See what you changed.** ``make linux-diff-config`` compares the current
   kernel configuration with the one obtained from ``bcm2711_defconfig`` and
   ``linux.fragment``:

   .. code-block:: bash

      $ make linux-diff-config
       I2C_CHARDEV m -> y
       SOUND y -> n
      -SND m

   Each line that starts with a space is an option you changed, with its old
   and new value (``y`` built into the kernel, ``m`` built as a module,
   ``n`` disabled). Lines that start with ``+`` or ``-`` are options that
   appear or disappear as a consequence: here ``SND`` disappears because it
   depends on ``SOUND``. Write in the fragment only the options you changed.

3. **Write the changes in** ``br2-external/board/upm-rpi4/linux.fragment``,
   with a text editor, in the format of a kernel ``.config`` file: add
   ``CONFIG_`` in front of each name. To disable an option, write
   ``# CONFIG_<name> is not set``, not ``CONFIG_<name>=n``:

   .. code-block:: text

      CONFIG_I2C_CHARDEV=y
      # CONFIG_SOUND is not set

4. **Check the fragment.** Run ``make linux-diff-config`` again. If it shows
   nothing, ``linux.fragment`` contains all your changes. If it still shows
   some lines, add them to the fragment.

5. **Apply the fragment and build the image.** ``make linux-reconfigure``
   merges ``bcm2711_defconfig`` and ``linux.fragment`` again and compiles the
   kernel; ``make`` generates the new ``sdcard.img``:

   .. code-block:: bash

      $ make linux-reconfigure
      $ make

   To check the value an option has now, use ``grep``:

   .. code-block:: bash

      $ grep CONFIG_I2C_CHARDEV build/linux-custom/.config
      CONFIG_I2C_CHARDEV=y

6. **Save the fragment in git**, from the folder of your repository, with a
   message that says which option you changed and why:

   .. code-block:: bash

      $ cd ..
      $ git add br2-external/board/upm-rpi4/linux.fragment
      $ git commit -m "lab3: enable the I2C character device in the kernel"

.. warning::

   A change made in ``make linux-menuconfig`` and not written in
   ``linux.fragment`` is lost the next time the fragment changes or
   ``output`` is deleted, and it is not in your repository.

.. seealso::

   Buildroot user manual:

   - `Storing the configuration of other components <https://buildroot.org/downloads/manual/manual.html#customize-store-package-config>`__: kernel and BusyBox configuration
   - `Infrastructure for packages using kconfig <https://buildroot.org/downloads/manual/manual.html#_infrastructure_for_packages_using_kconfig_for_configuration_files>`__: configuration fragments and the ``linux-diff-config`` target

Lab 3 is complete when the system boots with your network configuration and
your kernel fragment, and everything is in git. Mark it with the tag ``lab3``:

.. code-block:: bash

   $ git tag lab3
   $ git push origin lab3

   Raspberry Pi documentation: `The Linux kernel <https://www.raspberrypi.com/documentation/computers/linux_kernel.html>`__,
   the kernel of the Raspberry Pi and its configuration.
