.. image:: rpi/media/image1.jpeg




|image1|\ Embedded Linux Systems: Using Buildroot for building Embedded
Linux Systems on Raspberry Pi 4 Model B by Mariano Ruiz is licensed
under a `Creative Commons Attribution-ShareAlike 4.0 International
License <http://creativecommons.org/licenses/by-sa/4.0/>`__.

.. |image1| image:: rpi/media/image2.png
   :width: 0.91667in
   :height: 0.32292in


Embedded Linux With RPI
=======================


Document Overview
-----------------

This document describes the steps to develop an embedded Linux-based
system using the Raspberry PI board. The document has been specifically
written to use a Raspberry Pi 4 Model B, based on the Broadcom BCM2711
processor (four ARM Cortex-A72 cores). All the software elements used have a GPL license.

.. note:: 
   The time necessary to  complete all the tutorial steps is approximately 8 hours.    

Read all the instructions carefully before executing the practical part;
Otherwise, you will find errors, which are probably unpredicted. In
parallel, you need to review the slides available at the Moodle site or
at [RD1]


References
----------

1. Embedded Linux system development. `Slides <https://moodle.upm.es/titulaciones/oficiales/course/view.php?id=1969>`_

2. https://bootlin.com/training/embedded-linux/

3. Mastering Embedded Linux Programming - Second Edition. Packt.
   https://www.packtpub.com/product/mastering-embedded-linux-programming-second-edition/9781787283282

4. Raspberry Pi documentation. `Raspberry Pi hardware <https://www.raspberrypi.com/documentation/computers/raspberry-pi.html>`_
   and `config.txt <https://www.raspberrypi.com/documentation/computers/config_txt.html>`_.

5. The Buildroot user manual. https://buildroot.org/downloads/manual/manual.html

Building Linux using buildroot
------------------------------

Elements needed for the execution of these LABS
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In order to execute this lab properly, you need the following elements:

1. The VMware player software version 17.6.1 or above. Available at
   `Broadcom website <https://support.broadcom.com/group/ecx/productdownloads?subfamily=VMware+Workstation+Pro>`__ (free download and use but you need to register).
   This software has already been installed on the laboratory desktop
   computer.

2. A VMWare virtual machine with Ubuntu 24.04 and all the software
   packages installed is already available on the Desktop. This virtual
   machine is available for your personal use. If you want to set up
   your virtual machine by yourself, follow the instructions provided in
   `Annex I <#_annex_i:_Ubuntu>`__.

3. A Raspberry Pi, accessories and a USB cable are available at the
   laboratory.

4. Basic knowledge of Linux commands.

.. _sec-start-vm:

Starting the VMware
-------------------

Start VMware Player and open the RPI Virtual Machine. Wait until the
welcome screen is displayed (see :numref:`vmplayer` and :numref:`vmplayer-ubuntu`). Login as
“\ *ubuntu”* user using the password “ubuntu”.

.. figure:: rpi/media/image4.png
   :name: vmplayer
   :width: 10cm
   :height: 8cm
   :align: center

   Main screen of VMware player with some VM available to be executed
    
    
.. figure:: rpi/media/image5.png
   :name: vmplayer-ubuntu
   :width: 15cm
   :height: 10cm
   :align: center
   
   Ubuntu Virtual Machine login screen.

Open the **Firefox** web browser and download from
https://buildroot.org/, the version identified as **buildroot-2025.02.20**,
the Long Term Support release used in this course (use the download link, see
:numref:`webbuildroot`, and navigate searching for earlier releases if
necessary, https://buildroot.org/downloads/ ). Save the file
to the **Documents** folder in your account (:numref:`download`).

.. figure:: rpi/media/buildrootweb.png
   :name: webbuildroot
   :width: 10cm
   :height: 7cm
   :align: center
   
   Buildroot home page.

Buildroot is a tool to generate embedded Linux systems in our PC, and
then this Linux will be installed in the target.

.. figure:: rpi/media/buildrootdownload.png
   :name: download
   :width: 10cm
   :height: 7cm
   :align: center
   
   Example of Downloading Buildroot source code.

Create a folder “rpi” in “Documents”. Copy the file to the
“Documents/rpi” folder and decompress the file (:numref:`docfolder`).

.. figure:: rpi/media/documentsfolder.png
   :name: docfolder
   :width: 6.69375in
   :height: 1.5in
   :align: center
   
   Buildroot folder (the folder name depends on the version downloaded).

Right-click in the window and execute “Open in Terminal” or execute the
Terminal application from Dash home as shown in :numref:`terminal` (if “Open in
Terminal” is not available, search how to install it in Ubuntu).

.. figure:: rpi/media/openaterminal.png
   :name: terminal
   :width: 4.20139in
   :height: 2.0in
   :align: center
   
   Terminal application

In some seconds, a command window is displayed. Then, execute these
commands:

.. code-block:: bash 

    $ mkdir build
    $ cd build
    $ make O=$PWD -C /home/ubuntu/Documents/rpi/buildroot-2025.02.20/ menuconfig

.. important::
    
    The **build** folder will contain all the compilation of the embedded Linux generated. Remember to change to this folder before doing any operation with buildroot 
    

.. important::
    
    For this course, you will need to become familiar with the Linux Terminal use. On the Moodle site of this course, you can find a cheat sheet with the basic Linux commands. 

.. tip::
    
    In a Linux terminal, the “TAB” key helps you to  autocomplete the commands, folders, and file names. 

In some seconds, you will see a new window similar to :numref:`buildrootsetup`.

.. figure:: rpi/media/image10.png
   :name: buildrootsetup
   :width: 6.69375in
   :height: 3.20208in
   :align: center
   
   Buildroot setup screen.

.. _sec-configure-manual:

Configuring Buildroot for RPI4
------------------------------

Once the **Buildroot** configuration is started, it is necessary to
configure the different items. You need to navigate the different menus
and select the installation elements. Table I contains the specific
configuration of **Buildroot** for installing it in the Raspberry Pi.
Depending on the downloaded version, the organization and the items
displayed can differ. If an item of buildroot configuration does not
appear in the Table I leaves it with its default value.


.. important::

    The Buildroot configuration is an iterative process. In order to set up your embedded Linux system, you  will need to execute the configuration several times. 
    
.. warning::

   The tables have three columns. Check that you understand all the content shown.


Target Options
^^^^^^^^^^^^^^
This is the  selection of the processor to use (:numref:`target-options`).

.. list-table:: Target Options
   :name: target-options

   * - Target Architecture
     - AArch64 (little endian) 
     - ARM 64 bits
   * - Target Architecture Variants.
     - Cortex-A72
     - 
   * - Floating Point Strategy
     - VFPv4
     - 
   * - MMU  Page Size
     - 4KB
     -
   * - Target Binary Format
     - ELF
     - 

Toolchain
^^^^^^^^^
Cross Compiler, linker, and libraries to be  built to compile our embedded application. Select the options shown in the following table (:numref:`toolchain`). 

.. list-table:: Toolchain
   :name: toolchain
   :widths: 5 5 5
   
   * - Toolchain type
     - Buildroot toolchain
     - The Embedded Linux System will be compiled with tools integrated  into Buildroot
   * - Custom toolchain vendor name.
     - buildroot
     -
   * - C library
     - glibc
     - Library    containing the typical C  libraries used in  Linux    environments   (stdlib, stdio,   etc)
   * - Kernel Headers
     - Same as kernel being built
     - Include files for kernel
   * - Kernel Header Options
     - 6.6.x kernel headers
     - 
   * - Binutils Version
     - 2.43.1
     - Binutils contains  tools to manage    the binary files obtained in the   compilation of   the different     applications    
   * - GCC  compiler Version
     - gcc 13.x   
     - GCC tools version to be installed  
   * - Enable C++ support
     - Yes. 
     - Including support for C++ programming, compiling, and    linking. 
   * - Build cross gdb for the host
     - Yes. 
     - Includes the  support for GDB.  
   * - Add Python support 
     - Yes
     -
   * - GDB debugger version
     - gdb 15.x
     -

Build options
^^^^^^^^^^^^^
How Buildroot will build the code. Leave the default values.


System Configuration 
^^^^^^^^^^^^^^^^^^^^
Here you can define the basic configuration of the embedded Linux to generate and specific scripts to add additional functionality ( :numref:`sysconf`).

.. list-table:: System-configuration
   :name: sysconf

   * - Root FS skeleton
     - Default target skeleton. 
     - Linux folder filesystem organization for skeleton the embedded system 
   * - System hostname
     - **buildroot**   
     - Name of the embedded system
   * - System Banner
     - **Linux RPI 4**
     - Banner.
   * - Passwords encoding
     - sha 256 
     -
   * - Init System
     - Busybox
     -
   * - /dev management
     - Dynamic using devtmpfs + mdev
     - 
   * - Path to permissions for table  
     - **system/device_table.txt**  
     -
   * - Enable root login with password
     - yes
     - 
   * - Root password 
     - rpi
     -
   * - Busybox’ default shell 
     -  /bin/sh
     -
   * - Run a getty after boot
     - tty PORT: **console**. Baudrate: keep kernel default. TERM environment variable: vt100
     - 
   * - remount root filesystem read write during boot
     - Yes
     -
   * - Network interface to configure through DHCP
     - eth0
     -
   * - Set the system's default PATH
     - /bin:/sbin:/usr/bin:/usr/sbin  
     -
   * - Purge unwanted locales
     - yes
     -
   * - Leave the default values for all others
     - 
     -
   * - Custom scripts to run path **before** creating filesystem images
     - **your path**/buildroot-2025.02.20/board/raspberrypi4-64/post-build.sh 
     - your path -> "/home/...." os where you have decompressed buildroot
   * - Custom scripts to run inside the fakeroot environment 
     - 
     -
   * - Custom scripts to run **after** creating filesystem images
     - **your path**/buildroot-2025.02.20/board/raspberrypi4-64/post-image.sh 
     -                                                        


Linux Kernel
^^^^^^^^^^^^

This is the configuration of the Linux kernel. The specific location and version is specified among other parameters (:numref:`kernel`). See third column for details of git repo to use.


.. list-table:: kernel-configuration
    :name: kernel
    
    * - Kernel Version
      - Custom tarball. 
      - $(call github,raspberrypi,linux,576cc10e1ed50a9eacffc7a05c796051d7343ea4)/linux-576cc10e1ed50a9eacffc7a05c796051d7343ea4.tar.gz  
    * - Kernel configuration 
      - Using and intree defconfig file
      -
    * - Defconfigname
      - bcm2711
      - This file contains the specific configuration of the kernel for the RPI
    * - Kernel binary format
      - Image 
      -
    * - Kernel  compression format
      - gzip compression
      - 
    * - Build a Device Tree Blob (DTB)
      - Yes
      -
    * - Intree Device Tree Source file name 
      - broadcom/bcm2711-rpi-4-b broadcom/bcm2711-rpi-400 broadcom/bcm2711-rpi-cm4 broadcom/bcm2711-rpi-cm4s
      - 
    * - Need host OpenSSL 
      - Yes
      -
    * - Linux kernel Extensions
      - Nothing
      - 
    * -  Linux Kernel Tools 
      - Nothing
      - 
	  
Target Packages
^^^^^^^^^^^^^^^

Target packages option allows to select the software elements that will be installed in the filesystem of the embedded Linux. Additionally, this option installs the busybox package that contains the basic Linux commands (:numref:`busybox`). Buildroot creates the filesystem hierarchy following the Linux standard organization.


.. list-table:: Busybox and target packages	
        :name: busybox
        
	* - Busybox
	  - yes
	  - 
	* - Busybox configuration file to use
	  - package/busybox/busybox.config
	  - 
	* - Show packages that are also provided by busybox
	  - Yes
	  -
	* - Audio and video applications
	  - Default values
	  - 
	* - Compresssors and decompressors
	  - xz-utils
	  - 
	* - Debugging, profiling and benchmark
	  - **gdb, gdbserver, full debugger** 
	  - 
	* - Developments tools
	  - Default values
	  -  
	* - Filesystem  and flash utilities 
	  - Default values
	  - 
	* - Games
	  - Default values 
	  - 
	* - Graphic libraries and applications (graphic/text) 
	  - Default values 
	  - 
	* - Hardware handling 
	  - **Firmware>rpifirmware** **rpi4 (default)**	
	  - Path to a file stores as boot/config.txt: **your path**/board/raspberrypi4-64/config_4_64bit.txt
	* - Hardware handling 
	  - **Firmware>rpifirmware**	  
	  - Path to a file stored as boot/cmdline.txt: **your path**/board/raspberrypi4-64/cmdline.txt
	* - Hardware handling 
	  - **Firmware>rpifirmware** 
	  - **install DTB  overlays**
	* - Interpreters language and  scripting Libraries 
	  - Python3
	  - 
	* - Miscellaneous
	  - Default Values
	  -
	* - Libraries
	  - Default Values	
	  - 
	* - Networking applications 
	  - **ifupdown scripts**, **openssh**
	  - 
	* - Package Managers
	  - Default values
	  - 
	* - Real Time, Shell and  utilities
	  - Default Values
	  -  
	* - System Tools
	  - kmod, kmod utilities
	  - 
	* - Text Editor and Viewers
	  - Default Values
	  - 

File System Images
^^^^^^^^^^^^^^^^^^

This option selects the format of the root filesystem and the size (:numref:`filesystemimage`).

.. list-table:: Filesystem images
    :name: filesystemimage

    * - ext2/3/4 root filesystem 
      - ext4
      -
    * - filesystem label
      - rootfs
      -
    * - exact size 
      - **400M** Leave the other default values
      - Update this value with your specific needs
    * - Compression method 
      - No compression
      - 
    
Boot-loaders
^^^^^^^^^^^^

The Raspberry PI does not need an specific bootloader because it is incorporated in the firmware provided by Broadcom.

      
Host Utilities
^^^^^^^^^^^^^^      
Additional tools needed for ubuntu to create all the embedded images (:numref:`hostutils`).

.. list-table:: Host utilities	
    :name: hostutils

    * - host environment setup
      - Yes
      -
    * - host genimage
      - Yes
      -
    * - host dosfstools
      - Yes
      -
    * - host kmod
      - Yes, support **xz-compressed modules**
      - 
    * - host mtools
      - Yes
      -

Once you have configured all the menus, you need to exit, saving the
values (File->Quit).



.. _sec-configure-git:

Configuring Buildroot from your git repository
----------------------------------------------

This section is a second way to do what :ref:`sec-start-vm` and
:ref:`sec-configure-manual` do by hand. Instead of downloading Buildroot and
filling in the menus from scratch, you work inside the git repository you
cloned at the start of the course. It already contains Buildroot 2025.02.20
and a starting configuration for the Raspberry Pi 4. Every change you make to
the configuration is saved in the repository, so you can see what you changed,
go back to any earlier version, and rebuild exactly the same image later.

You use the same Buildroot commands as in the manual method. There are only
three differences:

1. The first time, you tell Buildroot where your configuration is.
2. After every ``make menuconfig``, you run ``make savedefconfig`` to save the
   configuration in your repository.
3. You save each change with ``git commit``.

.. important::

   Use one method or the other, not both in the same folder. If you follow
   this section, skip the Buildroot download in :ref:`sec-start-vm` and the
   ``build`` folder: everything happens inside your repository.

:numref:`config-methods` compares the two methods.

.. list-table:: Manual configuration and configuration from git
   :name: config-methods
   :header-rows: 1
   :widths: 3 5 5

   * -
     - Manual (previous sections)
     - From your git repository (this section)
   * - Buildroot source
     - ``buildroot-2025.02.20.tar.gz``, unpacked in ``Documents/rpi``
     - ``buildroot/`` folder of your repository (a git submodule pinned to
       2025.02.20)
   * - Starting configuration
     - Empty; you fill it in from the tables
     - ``upm_rpi4_defconfig``: the official Raspberry Pi 4 configuration
   * - Where your configuration is kept
     - Only in ``build/.config``. If you delete the folder, it is lost
     - ``br2-external/configs/upm_rpi4_defconfig``, in git
   * - Folder where you run ``make``
     - ``build/``
     - ``output/``, inside your repository
   * - Results
     - ``build/images/``
     - ``output/images/``

:numref:`repo-folders` lists the folders of your repository used in this lab.
The ``README.md`` file of the repository describes all of them.

.. list-table:: Folders of your repository used in this lab
   :name: repo-folders
   :header-rows: 1
   :widths: 4 6

   * - Folder or file
     - Contents
   * - ``buildroot/``
     - Buildroot 2025.02.20. **Never edit it.**
   * - ``br2-external/``
     - Your Buildroot customisation. Buildroot calls a folder like this a
       *BR2_EXTERNAL tree*
   * - ``br2-external/configs/upm_rpi4_defconfig``
     - Your Buildroot configuration: only the options that differ from the
       Buildroot defaults
   * - ``br2-external/board/upm-rpi4/``
     - Files for your board: ``config.txt`` for the boot partition,
       ``post-build.sh``, and ``rootfs-overlay/`` (files copied as they are
       into the root filesystem)
   * - ``output/``
     - Created by Buildroot. It is **not** saved in git: it can always be
       rebuilt from what is in git

Check your repository
^^^^^^^^^^^^^^^^^^^^^

Open a terminal and go to the folder of your repository. Replace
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
       ``$PWD`` is the current folder (your repository)
   * - ``BR2_EXTERNAL=$PWD/br2-external``
     - Your configurations, board files and packages are in ``br2-external``
   * - ``upm_rpi4_defconfig``
     - Load the configuration ``br2-external/configs/upm_rpi4_defconfig``

The command creates the ``output`` folder with a ``.config`` file and a
``Makefile`` that remembers these options. From now on, you work inside
``output`` and run ``make`` without options, as you would in the ``build``
folder of the manual method.

.. note::

   You only need this command again if you delete the ``output`` folder.

Configure Buildroot
^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

    $ cd output
    $ make menuconfig

The same configuration window as in :numref:`buildrootsetup` opens. Many
options in the tables of :ref:`sec-configure-manual` are already set:
processor, toolchain, kernel, firmware, filesystem type and host utilities.

Go through the tables of :ref:`sec-configure-manual`, menu by menu, and change
only the options whose value is different. With the starting configuration,
these are the changes:

- **Toolchain**: *Build cross gdb for the host* and *Add Python support*.
- **System configuration**: *System hostname*, *System banner*, */dev
  management* (mdev) and *Root password*.
- **Target packages**: *gdb*, *gdbserver* and *full debugger*; *python3*;
  *openssh*.
- **Filesystem images**: *exact size* 400M.

.. warning::

   Some options in the starting configuration point to files of your
   repository. Their values begin with ``$(BR2_EXTERNAL_UPM_RPI_PATH)``,
   which is the path of your ``br2-external`` folder. **Do not replace them**
   with the paths in the tables:

   - *Custom scripts to run before creating filesystem images* runs two
     scripts: the Raspberry Pi one from Buildroot, and
     ``br2-external/board/upm-rpi4/post-build.sh`` from your repository.
   - *Path to a file stored as boot/config.txt* is
     ``br2-external/board/upm-rpi4/config.txt``. To change ``config.txt``,
     edit that file and commit it.

   If you point these options to files inside ``buildroot/``, your changes
   to those files are not saved in your repository.

Exit saving the changes (File → Quit). The changes are now in
``output/.config``, which is **not** in git.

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

If a line shows a change you did not intend, go back to ``output``, run
``make menuconfig`` and ``make savedefconfig`` again, and fix it. When the
changes are right, save them in a commit and upload it to GitHub:

.. code-block:: bash

    $ git add br2-external
    $ git commit -m "lab2: configuration from the tutorial tables"
    $ git push

.. warning::

   The configuration file is saved in your repository, and so is the root
   password. Use only the lab password ``rpi`` there, never a password you
   use anywhere else. The Wi-Fi password is kept outside git (see
   :ref:`sec-git-equivalences`).

.. tip::

   Make one change, save it, review it, commit it. Small commits with clear
   messages are easier to review, and you can undo one of them without
   losing the others.

Build the image
^^^^^^^^^^^^^^^

.. code-block:: bash

    $ cd output
    $ make

This is the same build as in :ref:`sec-compiling`, with the same warnings:
the first build downloads all the sources and takes about an hour. Downloads
are kept in ``buildroot/dl``, which git ignores, so later builds do not
download them again.

When the build finishes, the image is in ``output/images/sdcard.img``. Write
it to the microSD card as explained in :ref:`sec-booting`, from the
``output`` folder instead of ``build``:

.. code-block:: bash

    $ sudo dd if=./images/sdcard.img of=/dev/sd<x> bs=4M status=progress conv=fsync

After booting the Raspberry Pi, check which version of your repository the
image was built from:

.. code-block:: bash

    # cat /etc/upm-build-info
    UPM_BUILD=lab1-1-g1a2b3c4
    BUILDROOT=2025.02.20
    DATE=2026-02-16T10:42Z

The ``post-build.sh`` script of your repository writes this file during the
build. ``lab1-1-g1a2b3c4`` means: one commit after the tag ``lab1``, commit
``1a2b3c4``. If it ends in ``-dirty``, the image was built with changes that
were not committed. :numref:`fig-traceability` explains how to go back from
an image to its commit.

When the lab works, mark that commit with the lab tag and upload it, from the
folder of your repository:

.. code-block:: bash

    $ cd ..
    $ git tag lab2
    $ git push origin lab2

.. _sec-git-equivalences:

Commands in the rest of this tutorial
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The rest of the tutorial uses the manual method. If you work from your
repository, use the equivalents in :numref:`git-equivalences`.

.. list-table:: Manual commands and their equivalents in your repository
   :name: git-equivalences
   :header-rows: 1
   :widths: 5 5

   * - Manual method
     - From your git repository
   * - Run commands in the ``build`` folder
     - Run them in the ``output`` folder of your repository
   * - ``make O=$PWD -C .../buildroot-2025.02.20/ <target>``
     - ``make <target>`` inside ``output``
   * - ``make menuconfig``
     - ``make menuconfig``, then ``make savedefconfig``, ``git diff`` and
       ``git commit``
   * - ``make distclean``
     - Do not use it: it also deletes all the downloads in ``buildroot/dl``.
       Instead, delete ``output`` (``rm -rf output`` from the folder of your
       repository) and load the starting configuration again. Your
       configuration is safe in ``br2-external/``
   * - ``make linux-menuconfig``
     - ``make linux-menuconfig``. Then copy the ``CONFIG_...`` lines you
       changed into ``br2-external/board/upm-rpi4/linux.fragment`` and
       commit it
   * - The ``build/images`` folder
     - The ``output/images`` folder
   * - Edit files in ``<buildroot-folder>/board/raspberrypi4-64/``
     - Edit the files in ``br2-external/board/upm-rpi4/``
   * - Copy files into ``${TARGET_DIR}`` from ``post-build.sh``
     - Put them in ``br2-external/board/upm-rpi4/rootfs-overlay/`` with
       their path in the root filesystem, for example
       ``rootfs-overlay/etc/network/interfaces``
   * - Write the Wi-Fi password in ``wpa_supplicant.conf``
     - Copy ``rootfs-overlay/etc/wpa_supplicant.conf.example`` to
       ``wpa_supplicant.conf`` in the same folder. That file is not saved in
       git, so the password is never uploaded to GitHub

.. important::

   Never edit files inside ``buildroot/`` or ``output/``. Changes in
   ``buildroot/`` are not part of your repository, and ``output/`` is
   deleted and rebuilt. Everything you change goes in ``br2-external/``,
   ``src/`` or ``latex/``, and is saved with a commit.


.. _sec-compiling:

Compiling buildroot
-------------------

In the Terminal Window execute the following command (:numref:`buildbuildroot`):

.. code-block:: bash
   :caption: Build Buildroot
   :name: buildbuildroot

    $ make O=$PWD -C /home/ubuntu/Documents/rpi/buildroot-2025.02.20/ 

If everything is correct, you will see a final window similar to the one
represented in :numref:`buildrootok`.

.. warning::

    In this step, buildroot will connect, using the internet, to different repositories. After downloading the code, Buildroot will compile the applications and generate a lot of files and folders. Depending on your internet speed access and the   configuration chosen, this step could take up to **two hours**. If you have errors in the buildroot configuration,  you could obtain errors in this compilation phase. Check your configuration correctly. Use “make O=$PWD -C /home/ubuntu/Documents/rpi/buildroot-2025.02.20/ clean” to clean up  your partial compilation.


.. note::

    `dl` subfolder in your buildroot folder contains all  the packages downloaded for the internet. If you want to  move your buildroot configuration from one computer to another, avoiding the copy of the virtual machine, you can copy this folder.                                            |

.. warning::

   If your building process fails different reasons could be the origin. consider to use the following actions. Make a copy of your `.config` file (hidden file in Linux) to save your configuration.
   
   .. list-table:: actions
   
       * - make O=$PWD -C /home/ubuntu/Documents/rpi/buildroot-2025.02.20/ clean
         - Build again buildroot
       * - make O=$PWD -C /home/ubuntu/Documents/rpi/buildroot-2025.02.20/ distclean
         - configure and build again buildroot
   
   

.. figure:: rpi/media/buildrootok.png
   :width: 6.68125in
   :height: 4.46389in
   :name: buildrootok
   :align: center

   Successful compilation and installation of Buildroot

**Buildroot** has generated some folders with different files and
subfolders containing the tools for generating your Embedded Linux
System. The next paragraph explains the main outputs obtained.

Buildroot Output.
-----------------

The main output files of the execution of the previous steps can be
located in the folder “build/images”. :numref:`operations` summarizes the use of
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

Write the `sdcard.img` file to your microSD card from the **build** folder.
`sdcard.img` already contains the partition table and both partitions, so the
card does not need to be formatted first, and writing it again replaces
everything that was on the card.

1. Insert the card and find its device name. Compare the list before and after
   inserting it: the card is the new disk whose size matches your card
   (for example `sdb`, 29.7G).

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
   `<x>` is the letter Linux gives to your microSD card, typically “b” or “c”.
   Check it with `lsblk` every time. **Never** use “a”: `/dev/sda` is the disk
   of the virtual machine, and `dd` would erase Ubuntu.

.. seealso::

    `gparted` shows the two partitions written on the card (FAT32 boot and ext4 root filesystem).

.. _sec-booting:

Booting the Raspberry Pi.
-------------------------

:numref:`rpi4b` displays a Raspberry Pi. The description of this card, its
functionalities, interfaces, and connectors are explained in the ref
[RD2]. The fundamental connection requires:

a) To connect a USB to RS232 adapter (provided) to the raspberry-pi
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
in :numref:`RPIBoot`. Take into account that this System On Chip (SoC), the
BCM2711, contains two different processors: a :term:`GPU` and an ARM
CPU. The GPU starts first and runs closed Broadcom firmware, whose source
code is not available:

1. A boot ROM inside the BCM2711 loads the bootloader stored in the SPI
   EEPROM of the board. (The Raspberry Pi 3 used *bootcode.bin* on the SD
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

The config.txt file contains essential information to boot the Linux OS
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

To open the serial console you need access to the serial port. Do this
once in the virtual machine, then log out and log in again:

.. code-block:: bash

   $ sudo usermod -aG dialout $USER

Then open a Terminal and run `picocom` (no `sudo` needed). To exit picocom,
press Ctrl+A and then Ctrl+X.

.. code-block:: bash

   $ picocom -b 115200 /dev/ttyUSB0

**Apply the power to the Raspberry PI,** and you will see the booting
messages. If you prefer a graphical program, `putty` works the same way
(also without `sudo`): configure it as shown in :numref:`putty` and press
“Open”.

.. tip::
    **[Serial interface identification in Linux]:** In Linux the  serial devices are identified typically with the names       /dev/ttyS0, /dev/ttyS1, etc. In the figure, the example has   been checked with a serial port implemented with a USB-RS232 converter. This is the reason why the name is **/dev/ttyUSB0**.   In your computer, you need to find the identification of   your serial port. Use Linux **dmesg** command to do this.    


.. figure:: rpi/media/image19.png
   :alt: Putty serial line
   :width: 4.90093in
   :height: 4.28723in
   :name: putty
   :align: center

   Putty program main window.

After a few seconds, you will see a lot of messages displayed on the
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

    **[DHCP Server]:** The DHCP server providing the IP address  to the RPI should be active in your network. In the UPM ETSIST labs, there is no cabled network, only WIFI. If you are using the RPI at home, the DHCP server is running in your router. The method used to assing IP addresses is different from one manufactures to others. If you want to know the IP address assigned, you have two options: use a serial cable connected to the RPI (`ip addr` command) or check the router status web page and display the table of the DHCP clients connected. Looking for the MAC in the list, you will obtain the IP address.         


Connecting the RPI to the cabled ethernet network
-------------------------------------------------

Inspecting the configuration of the network interface generated automatically by Buildroot
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Inspect the content of `/etc/network/interfaces` and `/etc/init.d/S40network`. You will see content similar to this in the
`interfaces` file:

.. code-block:: bash

   # interface file auto-generated by buildroot

   auto lo
   iface lo inet loopback

   auto eth0
   iface eth0 inet dhcp
   	pre-up /etc/network/nfs_check
   	wait-delay 15
   	hostname $(hostname)

This configuration activates the use of eth0 with DHCP support. Test the
connectivity, trying to connect to another computer in the laboratory.
Use the ping command.


.. note::

    **[Help]:** If you run the ping command in the Raspberry   trying to connect with a computer in the laboratory, you      probably obtain a connection timeout. Consider that   computers running Windows could have the firewall activated. You can also try to run the ping on a windows computer or on Linux virtual machine. In this case, the RPI does not have a  firewall running, and the connection should be successful.   

.. admonition:: Question

    What is the MAC address of your RPI interface? Use the `dmesg` command to see the kernel boot parameters and identify the method used to get the MAC address from the hardware. 


Adding WIFI support 
-------------------

Adding mdev support to Embedded Linux
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


The Wi-Fi chip needs its firmware loaded when the driver starts, and
`mdev` does that. Because the System Configuration selects
**/dev management: Dynamic using devtmpfs + mdev**, Buildroot already
installs the two files that `mdev` needs. You do not need to copy them.
Check that they are in the target filesystem:

.. code-block:: bash

   $ ls build/target/etc/init.d/S10mdev build/target/etc/mdev.conf

.. note::

    [mdev] mdev provides a method to add or remove hotplug devices in Linux.  


Adding the Broadcom firmware support for Wireless hardware
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The hardware element included in the RPI-4 for the Wireless
communication is implemented with the BCM43438 chip. It is needed to
include the software packages with the firmware’s chip and the wireless
utilities.

1. Execute “make ……. menuconfig”. Navigate to “Target Packages->Hardware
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

   b. Add these lines to ./board/raspberrypi4-64/post-build.sh.

.. code-block:: bash

   cp <buildroot-folder>/board/raspberrypi4-64/interfaces ${TARGET_DIR}/etc/network/interfaces
   cp <buildroot-folder>/board/raspberrypi4-64/wpa_supplicant.conf ${TARGET_DIR}/etc/wpa_supplicant.conf

c. Create the file `*<buildroot-folder>*/board/raspberrypi4-64/interfaces`
   adding the highlighted content:

.. code-block:: bash
   :emphasize-lines: 10,11,12,13,14
   
   auto lo
   iface lo inet loopback

   auto eth0
   iface eth0 inet dhcp
   	pre-up /etc/network/nfs_check
   	wait-delay 15
   	hostname $(hostname)

   auto wlan0
   iface wlan0 inet dhcp
          pre-up wpa_supplicant -B -iwlan0 -c/etc/wpa_supplicant.conf
          post-down killall -q wpa_supplicant
          wait-delay 15

d. Create the file
   `*<buildroot-folder>*/board/raspberrypi4-64/wpa_supplicant.conf` with this
   content (ask professors about the values to be provided as SSID and
   Key-passwd). You can define as many WIFIs as you want.

.. code-block:: bash

   network={
       ssid="SSID"
       key_mgmt=WPA-PSK
       psk="PASSWORD"
       priority=9
   }

3. Perform a `*make*` and burn again the new image in the micro SDcard. Boot the
   Raspberry and check that you can connect to the wireless network.
   
   
Customizing the Linux kernel
----------------------------

Kernel configuration
^^^^^^^^^^^^^^^^^^^^

Execute the following command to configure the Linux Kernel in Buildroot

.. code-block:: bash
   
   $ make  O=$PWD -C /home/ubuntu/Documents/rpi/buildroot-2025.02.20/ linux-menuconfig
   
Using the different menus you can configure specific kernel features, add support for specific device drivers and multiple additional functionalities. The compilation of the Linux kernel package is done with this command:

.. code-block:: bash
   
   $ make  O=$PWD -C /home/ubuntu/Documents/rpi/buildroot-2025.02.20/ linux-rebuild

In order to get the new sdcard.img file execute:

 .. code-block:: bash
   
   $ make  O=$PWD -C /home/ubuntu/Documents/rpi/buildroot-2025.02.20/  
