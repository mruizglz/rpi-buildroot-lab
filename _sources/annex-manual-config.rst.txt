.. _annex-manual-config:

Appendix B. Configuring Buildroot manually
==========================================

This appendix keeps the original way of preparing :term:`Buildroot`: downloading it from
its web page and filling in the whole configuration by hand, starting from an
empty configuration. The tables in :ref:`sec-configure-manual` list every
option of the course configuration with its value and an explanation.

Downloading Buildroot
---------------------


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
then this Linux will be installed in the :term:`target`.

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

Open a terminal in the “Documents/rpi” folder: right-click in the window
and execute “Open in Terminal”, or use the Terminal application
(:numref:`terminal`).


In some seconds, a command window is displayed. Then, execute these
commands:

.. code-block:: bash 

    $ mkdir build
    $ cd build
    $ make O=$PWD -C ~/Documents/rpi/buildroot-2025.02.20/ menuconfig

.. important::
    
    The **build** folder will contain all the compilation of the embedded Linux generated. Remember to change to this folder before doing any operation with buildroot 
    

In some seconds, you will see a window similar to :numref:`buildrootsetup`.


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
     - :term:`ARM` 64 bits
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
     - :term:`ELF`
     - 

Toolchain
^^^^^^^^^
:term:`Cross Compiler <cross-compiler>`, linker, and libraries to be  built to compile our embedded application. Select the options shown in the following table (:numref:`toolchain`). 

.. list-table:: Toolchain
   :name: toolchain
   :widths: 5 5 5
   
   * - Toolchain type
     - Buildroot :term:`toolchain`
     - The Embedded Linux System will be compiled with tools integrated  into Buildroot
   * - Custom toolchain vendor name.
     - buildroot
     -
   * - C library
     - glibc
     - Library    containing the typical C  libraries used in  Linux    environments   (stdlib, stdio,   etc)
   * - Kernel Headers
     - Same as :term:`kernel` being built
     - Include files for kernel
   * - Kernel Header Options
     - 6.6.x kernel headers
     - 
   * - Binutils Version
     - 2.43.1
     - Binutils contains  tools to manage    the binary files obtained in the   compilation of   the different     applications    
   * - GCC  compiler Version
     - gcc 13.x   
     - :term:`GCC` tools version to be installed  
   * - Enable C++ support
     - Yes. 
     - Including support for C++ programming, compiling, and    linking. 
   * - Build cross gdb for the host
     - Yes. 
     - Includes the  support for :term:`GDB`.  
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
      - Using and intree :term:`defconfig` file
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

Target :term:`packages <package>` option allows to select the software elements that will be installed in the filesystem of the embedded Linux. Additionally, this option installs the busybox package that contains the basic Linux commands (:numref:`busybox`). Buildroot creates the filesystem hierarchy following the Linux standard organization.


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

This option selects the format of the :term:`root filesystem` and the size (:numref:`filesystemimage`).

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

The Raspberry PI does not need an specific bootloader because it is incorporated in the :term:`firmware` provided by Broadcom.

      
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

Compiling Buildroot
-------------------

In the **build** folder, execute:

.. code-block:: bash

    $ make O=$PWD -C ~/Documents/rpi/buildroot-2025.02.20/

The results are in the folder “build/images”. If the build fails, these
commands can help:

.. list-table:: Actions when the manual build fails

    * - make O=$PWD -C ~/Documents/rpi/buildroot-2025.02.20/ clean
      - Build again buildroot
    * - make O=$PWD -C ~/Documents/rpi/buildroot-2025.02.20/ distclean
      - configure and build again buildroot

With this method, the rest of the tutorial applies with these changes: run
the commands in the **build** folder instead of ``output``, and add files to
the root filesystem by copying them to ``${TARGET_DIR}`` in
``<buildroot-folder>/board/raspberrypi4-64/post-build.sh``.
