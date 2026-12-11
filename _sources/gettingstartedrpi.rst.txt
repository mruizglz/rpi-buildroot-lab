Getting started with RPI
========================

This document describes the essential steps students have to follow to
boot the Raspberry Pi with a Linux-based distribution such as Raspberry
PI :term:`OS`. After performing the operating system installation, the student
must investigate the software tools installed and their potential.
Finally, the student must implement a software application that measures
3D acceleration using a transducer. The following variants of
application are proposed to the student:

1. Develop a simple console program developed in the C/C++ language.

2. (Optional) Develop an equivalent application using Python.


.. note::

    **[Time to complete the laboratory]:** The time necessary to complete steps 1 to 3 in this tutorial is approximately 4 hours. 



Reference Documentation
-----------------------

The following documentation has to be read and checked.

1. http://www.raspberrypi.org/help/. This web contains some guides and
   documents covering a lot of topics

2. https://projects.raspberrypi.org/en . RPI application examples

3. http://www.python.org. Phyton resources, tutorial, and reference

4. https://www.raspberrypi.org/courses/learn-python

5. http://i2c.info/i2c-bus-specification

Operating System Installation
-----------------------------

Downloading and installing Raspberry PI OS 
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Several Linux and Android distributions can be installed on the
Raspberry Pi platform. These Operating System distributions also include
multiple software applications and tools such as text editors, music
players, video editing and playing, games, development tools, etc.

Follow the steps below to install the Raspbian Operating System:

1) Download the `Raspberry PI Imager <https://www.raspberrypi.com/software/>`_ tool for your specific OS. 
After doenaloding check the file permissions and apply execution permissions in Linux if needed.

2) Execute the application, and a window will be displayed. 

   1) First, choose the Raspberry PI hardware, in this case, **Raspberry PI 4 Model B** (see :numref:`imagerhw`).
   2) Choose the Operating System (see :numref:`imageros`) and **Raspberry PI OS 64 bits version**.
   3) Next, choose the storage device where the OS image will be written (see :numref:`imagerstorage`).
   4) Now, set the device hostname (see :numref:`imagerhostname`).
   5) Then, set the localisation options (see :numref:`imagerlocalisation`). Set the keyboard to your language.
   6) Next, set the user configuration (see :numref:`imageruser`). Set the username to **rpi-student** and the password to **rpi**.
   7) Now, set the WiFi configuration (see :numref:`imagerwifi`). Set the :term:`SSID` to **RPI** and the password that your instructor gives you in class.
   8) Enable :term:`SSH` so you can connect remotely to the RPI (see :numref:`imagerssh`).
   9) Finally, write the image to the :term:`SD` card (see :numref:`imagerwrite`).

.. warning::
   **[VERY IMPORTANT]:** Confirm the destination device where the image is burned because this information is not recoverable.

3) Wait until the program ends writing the SD Card **(this can take up to one hour depending on your SD card category and model)**.


.. note::
   You can find more information about the Raspberry Pi Imager tool in the `official documentation <https://www.raspberrypi.com/documentation/computers/getting-started.html#install-using-imager>`_


.. figure:: rpi/media/imagerhwselect.png
   :name: imagerhw
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager HW model
   
.. figure:: rpi/media/imagerosselect.png
   :name: imageros
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager OS selection

.. figure:: rpi/media/imagerstorage.png
   :name: imagerstorage
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager Storage selection

.. figure:: rpi/media/imagerhostname.png
   :name: imagerhostname
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager device hostname

.. figure:: rpi/media/imagerlocalisation.png
   :name: imagerlocalisation
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager localisation and keyboard settings

.. figure:: rpi/media/imageruser.png
   :name: imageruser
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager user settings

.. figure:: rpi/media/imagerwifi.png
   :name: imagerwifi
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager WiFi settings

.. figure:: rpi/media/imagerssh.png
   :name: imagerssh
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager SSH settings

.. figure:: rpi/media/imagerwrite.png
   :name: imagerwrite
   :width: 10cm
   :height: 8cm
   :align: center

   Raspberry Pi Imager write SD card


Setting up the Raspberry Pi
^^^^^^^^^^^^^^^^^^^^^^^^^^^

We need to interact with the Raspberry Pi for the activities described
in this document. There are three ways to establish this interaction:

-  The easiest one is connecting an HDMI monitor, a :term:`USB` keyboard, and a
   USB mouse. This configuration allows us to use the Raspberry Pi as we
   would with a regular computer. Once the RPI is booted, we can set the
   WiFi connections and other settings such as enable the use of a
   serial line.

-  Opening an SSH session between your computer and the Raspberry Pi
   without connecting additional peripherals. This kind of configuration
   is known as headless start (use the `rpi-student` login). 

   The Raspberry Pi must be connected to the same network as your
   computer. First, you need to discover the Raspberry Pi :term:`IP` address
   (see the section `Discovering the RPI IP address`_).

-  Use the serial USB-TTL cable that you need to connect to the :term:`GPIO`
   expansion connector. This requires first to enable the serial line in
   the Raspberry PI OS using the `raspi-config <https://www.raspberrypi.com/documentation/computers/configuration.html#list-of-options>`_ tool.
   The connection of the USB-TTL cable is depicted in :numref:`rpiwithconnector`.


.. figure:: rpi/media/rpi3withconnector.png
   :name: rpiwithconnector
   :width: 8cm
   :height: 8cm
   :align: center

   Detail of expansion connector highlighting the USB-TTL :term:`RS232`


.. note::

   **[VERY IMPORTANT]:** In the UPM lab, there is no option to connect the RPI to the ethernet cabled network; only a      
   dedicated WIFI (with no internet connection) is available  (SSID: RPI)

Reviewing the SD card content 
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1) Plug in the SD card into the computer.

2) You should now see one new drive in the System Explorer (Windows)/Nautilus (Ubuntu)
   named "boot". In Linux you will see two partitions mounted in your
   system. Open the partition/unit identified as "boot".


.. note::

     **[VERY IMPORTANT]:** This is the partition used by Raspberry to make the necessary hardware configuration before starting the operating system. Beware of not    deleting or modifying files other than those described in this  manual, or the Raspberry may not boot.  


3) List the content of the boot partition (:term:`FAT32`) and identify the files
   as in :numref:`usdcardfat` (Ubuntu Linux).

.. figure:: rpi/media/usdcardfat.png
   :name: usdcardfat
   :width: 15cm
   :height: 10cm
   :align: center

   Files available in the FAT32 partition


Booting the RPI
^^^^^^^^^^^^^^^

Insert the SD card and connect the power supply and all other cables
needed. The first time you boot your RPI you will see how the RPI is
configured (this information is only displayed in the HDMI monitor) and
rebooted. Wait 1 or 2 minutes (this depends again on your SD card
category) until the RPI is completely booted.

.. note::

    **[Security]:** Having the default user and password supposes a security issue, more if the SSH sessions are enabled. You can always change the password by executing the command `passwd` once logged in.  

Discovering the RPI IP address
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To open an SSH session from your computer to the Raspberry Pi you need
to know its IP address. There are multiple ways to discover the
Raspberry Pi IP address:

a) Use an `IP Scanner utility <https://www.softperfect.com/products/networkscanner>`_, 
   and scan in the range of your network. For example, you can quickly identify a
   Raspberry Pi as they use the hostname "raspberrypi.local" by default.
   This tool cannot be used at the UPM lab.
   
b) If you know your Raspberry Pi :term:`MAC` address, you can set the :term:`DHCP`
   server to assign a static IP to the Raspberry Pi MAC. This is
   typically done in the router configuration. Please, consider that
   Ethernet and WiFi ports have different MAC addresses. In the
   laboratory, your Raspberry can have only a dynamically assigned IP in
   the WIFI network with SSID RPI (ask your instructor to verify the
   configuration). 

c) You could open an RS232 serial connection in the Raspberry Pi GPIO
   ports and use the command line (`ip addr` command) to obtain the IP or
   set the desired IP and netmask.


Raspberry Pi OS Update
^^^^^^^^^^^^^^^^^^^^^^

You can update and upgrade the OS if you have an internet connection.
Please, do not update the OS during the classes, as this operation will
require some time. You can update the OS by running the following
commands:

.. code-block:: bash
    :caption: RPI OS update
    
    $ sudo apt update
    $ sudo apt upgrade
    
    
Compiling & linking a C program in Linux
-----------------------------------------------

In Linux, C programs are tipically compiled and linked with the help of the "make"
command. This command searches for a "Makefile". A "Makefile" is a text file
with the necessary information to organize the compilation and linking process. For example, if we have a C program called *myprogram.c*, the corresponding "Makefile" must be in the
same directory of *myprogram.c* and we want to compile it and link with the glibc, libthread and libm libraries, one possible Makefile is shown below. The result will be *myprogram.o* and
*myprogram* (executable). The compiler used is gcc, the include files are located in a system folder (/usr/include) and the libraries are located in /usr/lib. 
The compiler flags are set to show all warnings and create debugging sysmbols. 
Executing "make" will create the object file and the executable. The command "make clean" will remove the object file and the executable.
T


.. code-block:: Makefile
   :caption: Detail Makefile

   DEBUG= -g -O0 #Debugging Level
   #Compiler command
   CC?= gcc 
   INCLUDE= -I/usr/include #Include directory
   #Compiler Flags
   CFLAGS= $(DEBUG) -Wall $(INCLUDE)  
   #Linker Flags
   LDFLAGS= -L/usr/lib 
   #Libraries used if needed
   LIBS= -lpthread -lm 

   SRC = myprogram.c

   OBJ 	= $(SRC:.c=.o)
   BIN 	= $(SRC:.c=)

   $(BIN):	 $(OBJ)
   	@echo [link] $@
   	$(CC) $(LDFLAGS) -o $@ $<  $(LIBS)
   .c.o:
   	@echo [Compile] $^
   	$(CC) -c $(CFLAGS) $< -o $@

   clean:
   	@rm -f $(OBJ) $(BIN)



Compiling and linking a C++ program
-----------------------------------

To compile a C++ program, the ``Makefile`` uses the C++ compiler, ``g++``,
through the variable ``CXX``, and its options through ``CXXFLAGS``. The
``Makefile`` in :numref:`makefile-cpp` builds the program *app* from the files
*main.cpp* and *func.cpp*. Running ``make`` creates the object files
*main.o* and *func.o* and the executable *app*; ``make clean`` deletes them.

.. code-block:: Makefile
   :caption: Example Makefile for a C++ program
   :name: makefile-cpp

   # C++ compiler. "?=" keeps the value of CXX if it is given from outside,
   # for example "make CXX=aarch64-linux-g++" to cross-compile
   CXX ?= g++

   # -O0: no optimisation, -g: debugging symbols for gdb, -Wall: all warnings
   CXXFLAGS ?= -O0 -g
   CXXFLAGS += -Wall

   # Libraries to link: -lm is the math library
   LIBS = -lpthread -lm

   SRC = main.cpp func.cpp
   OBJ = $(SRC:.cpp=.o)
   BIN = app

   $(BIN): $(OBJ)
   	@echo [link] $@
   	$(CXX) $(LDFLAGS) -o $@ $^ $(LIBS)

   %.o: %.cpp
   	@echo [compile] $<
   	$(CXX) $(CXXFLAGS) -c $< -o $@

   clean:
   	rm -f $(OBJ) $(BIN)

   .PHONY: clean

The differences with the C ``Makefile`` are:

- ``CXX`` and ``CXXFLAGS`` replace ``CC`` and ``CFLAGS``.
- ``$(SRC:.cpp=.o)`` gets the object names from the ``.cpp`` files.
- The rule ``%.o: %.cpp`` compiles each ``.cpp`` file.
- The program is linked with ``$(CXX)``. ``g++`` adds the C++ standard
  library automatically; linking with ``gcc`` fails with errors such as
  ``undefined reference to std::cout``.

.. note::

   To call C functions from C++ code, declare them in the header inside
   ``extern "C" { ... }``. Otherwise the linker does not find them, because
   C++ changes the names of the functions internally.

.. warning::

   The command lines of a rule (the indented lines) must start with a **tab**,
   not with spaces. If you copy this Makefile from the web page, the tabs
   become spaces and ``make`` fails with ``*** missing separator. Stop.``
   Replace the spaces at the start of those lines with a tab.


Integration of a 3-axis accelerometer with Raspberry Pi
-------------------------------------------------------

The MPU-6000 is a motion sensor with a 3-axis accelerometer and a 3-axis
gyroscope. In this lab you only use the accelerometer, through the
:term:`I2C` bus of the Raspberry Pi. The MPU-6050 is the same sensor with
only the I2C interface; the registers and the program are the same for both.

Specifications
^^^^^^^^^^^^^^

Investigate the functions and commands needed and implement a C/C++ program
that meets the following requirements:

1. Show the values of the 3-axis acceleration obtained from the MPU-6000
   :term:`I2C` sensor, in units of *g* (1 g = 9.81 m/s²), with two
   decimals.

2. Show a new reading every 3 seconds.

3. If the sensor cannot be opened or does not answer, show a clear error
   message and end with an error code.

Write the program in ``src/accel-mpu/`` of your repository. It already
contains a skeleton (``accel-mpu.c``) and a ``Makefile``. Commit your work
and finish with the tag ``lab1``.

Connecting the sensor
^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Connection of the MPU-6000 module to the 40-pin header
   :name: mpu-wiring
   :header-rows: 1
   :widths: 2 3 5

   * - Sensor pin
     - Raspberry Pi pin
     - Notes
   * - VCC
     - Pin 1 (3.3 V)
     - Do not use 5 V
   * - GND
     - Pin 6 (GND)
     -
   * - SDA
     - Pin 3 (GPIO2, SDA1)
     - I2C data
   * - SCL
     - Pin 5 (GPIO3, SCL1)
     - I2C clock
   * - AD0
     - Not connected, or GND
     - Selects the address: 0x68 with AD0 low, 0x69 with AD0 high

In the IoT project you will add a second sensor on the same bus, the colour
sensor (:ref:`sec-tcs34725`); then use a breadboard as in
:numref:`fig-i2c-breadboard`.

.. warning::

   Connect and disconnect the sensor with the Raspberry Pi turned off.

Checking the sensor from the terminal
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Before writing any code, check that Linux sees the sensor. Enable the I2C
interface (see question 2) and install the ``i2c-tools`` package. Then:

.. code-block:: bash

    $ ls /dev/i2c*                 # the bus of the header is /dev/i2c-1
    $ i2cdetect -y 1               # the sensor appears as 68 (or 69)
    $ i2cget -y 1 0x68 0x75        # WHO_AM_I register: must answer 0x68

If ``i2cdetect`` shows no device, check the wiring before going on.

Registers you need
^^^^^^^^^^^^^^^^^^

The sensor is controlled by reading and writing 8-bit registers.
:numref:`mpu-registers` lists the ones used in this lab. Look them up in the
*MPU-6000/MPU-6050 Register Map and Descriptions* document of the
manufacturer (TDK InvenSense) to understand each bit.

.. list-table:: MPU-6000 registers used in this lab
   :name: mpu-registers
   :header-rows: 1
   :widths: 2 3 6

   * - Address
     - Name
     - Use
   * - 0x75
     - WHO_AM_I
     - Identifies the sensor. Reads 0x68
   * - 0x6B
     - PWR_MGMT_1
     - Check the default value and configure the sensor to not sleep
   * - 0x1C
     - ACCEL_CONFIG
     - Selects the range: ±2 g, ±4 g, ±8 g or ±16 g
   * - 0x3B to 0x40
     - ACCEL_XOUT_H … ACCEL_ZOUT_L
     - Acceleration in X, Y and Z: six bytes, two per axis

Each axis is a 16-bit signed number (two's complement), sent as two bytes,
**high byte first**. To convert it to *g*, divide by the sensitivity of the
selected range: 16384 for ±2 g (the default), 8192 for ±4 g, 4096 for ±8 g
and 2048 for ±16 g.

.. tip::

   With the sensor flat and still, the result should be close to
   X = 0 g, Y = 0 g, Z = 1 g: the only acceleration is gravity.

Accessing I2C from a C program: first approach
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Linux gives access to the I2C bus through the device file ``/dev/i2c-'x'``
(driver ``i2c-dev``). The usual sequence is:

1. ``open()`` the device ``/dev/i2c-'x'``.
2. ``ioctl()`` with ``I2C_SLAVE`` and the address of the sensor (0x68), so
   that the following operations go to it (header ``<linux/i2c-dev.h>``).
3. To write a register, ``write()`` two bytes: the register address and the
   value.
4. To read registers, ``write()`` one byte with the address of the first
   register, then ``read()`` the number of bytes you need. The sensor
   advances the register address automatically, so one read of six bytes
   from 0x3B returns the three axes.
5. ``close()`` the device when the program ends.

Check the return value of every call and use ``perror()`` to show the reason
of an error.


Accessing I2C from a C program: the ``I2C_RDWR`` approach
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Reading a register with ``write()`` and ``read()`` makes **two separate I2C
transactions**: the first one sends the address of the register and ends
with a STOP condition; the second one starts again and reads the data.

The ``I2C_RDWR`` request of ``ioctl()`` sends several messages as **one
combined transaction**: between the write of the register address and the
read of the data there is a *repeated START* instead of a STOP and a new
START. :numref:`i2c-sequences` compares both sequences on the bus.

.. code-block:: text
   :caption: Reading the six acceleration bytes, as seen on the I2C bus
   :name: i2c-sequences

   write() + read(): two transactions
     S | 0x68+W | 0x3B | P          S | 0x68+R | X_H X_L Y_H Y_L Z_H Z_L | P

   ioctl(I2C_RDWR): one combined transaction
     S | 0x68+W | 0x3B | Sr | 0x68+R | X_H X_L Y_H Y_L Z_H Z_L | P

   S = START   Sr = repeated START   P = STOP   W/R = write/read bit

The combined transaction is the sequence that the MPU-6000 datasheet
describes for reading registers, and it has two advantages:

- **It is atomic.** The bus is not released between the write and the read,
  so no other program or bus master can use the sensor in between and
  change the register being read.
- **The address goes in each message.** ``I2C_RDWR`` does not need the
  ``ioctl(fd, I2C_SLAVE, 0x68)`` call, and the same file descriptor can talk
  to several devices on the bus.

Many sensors, the MPU-6000 included, also accept the two separate
transactions, because they remember the register address after the STOP.
Others require the repeated START, and then only ``I2C_RDWR`` works.


Suggested improvements
^^^^^^^^^^^^^^^^^^^^^^

- **Offsets.** Even when the sensor is still, the values are not exactly
  0, 0 and 1 g. Analyse the problem of offsets in the values returned, and
  define and implement a method to get corrected values. For example: at
  start-up, with the sensor flat and still, average a number of readings,
  compute the offset of each axis with respect to the expected values, and
  subtract it from every later reading.

- **Stop with Ctrl+C.** Make the program end cleanly when Ctrl+C is pressed:
  close the device and show a final message. Ctrl+C sends the signal
  ``SIGINT``; install a handler with ``sigaction()`` that sets a variable of
  type ``volatile sig_atomic_t``, and check it in the main loop.

- **Range.** Let the user choose the range (±2 g … ±16 g) with a
  command-line argument, and apply the right sensitivity.


Optional: Python Script
^^^^^^^^^^^^^^^^^^^^^^^

For advanced students, the implementation of this exercise in Python is
proposed. For this, you can use any of the multiple Python modules that
gain access to I2C interface in the Raspberry Pi.

.. _sec-document-check-code:

Documenting and checking your code
----------------------------------

From now on, comment your C code so that **Doxygen** can build its
documentation, and check it with **cppcheck**, a static analyser. Your
repository is prepared for both, and GitHub Actions runs them on every push.

**Comments for Doxygen.** A comment that starts with ``/**`` is read by
Doxygen. Use three kinds:

- the **file**: every file starts with a ``@file`` comment (Doxygen ignores the
  files without it);
- each **function** that other files use: what it does (``@brief``), its
  parameters (``@param``) and what it returns (``@return``), usually in the
  ``.h`` file;
- the important **constants** and ``struct`` fields: a short ``/**< ... */``
  comment after them.

.. code-block:: c

   /**
    * @file mpu6000.h
    * @brief Access to the MPU-6000 accelerometer over I2C.
    * @author First-name Last-name
    */

   #define MPU_ADDR 0x68   /**< I2C address of the sensor (AD0 low). */

   /**
    * @brief Reads the three axes of the accelerometer.
    *
    * @param fd       File descriptor of /dev/i2c-1.
    * @param[out] g   Acceleration of X, Y and Z, in g.
    * @return 0 on success, -1 if the I2C transaction fails.
    */
   int mpu_read_accel(int fd, double g[3]);

The program of your repository, ``src/accel-mpu/accel-mpu.c``, is already
commented this way. Install Doxygen on the host PC and build the HTML of your
report: Sphinx runs Doxygen and the report gets a link *Documentation of the
code (Doxygen)*.

.. code-block:: bash

   $ sudo apt install doxygen cppcheck
   $ sphinx-build -b html docs docs/_build/html

Doxygen lists the functions without a comment in
``docs/_build/doxygen/warnings.txt``.

**Static analysis with cppcheck.** cppcheck reads your code without running it
and finds mistakes that the compiler does not report, such as reading out of
an array or forgetting to free memory:

.. code-block:: bash

   $ cppcheck --enable=warning,style,performance,portability --inline-suppr src

For example, for a program that writes ``a[4] = 1;`` in an array declared as
``int a[4];``, cppcheck reports:

.. code-block:: text

   src/test.c:4:3: error: Array 'a[4]' accessed at index 4, which is out of bounds. [arrayIndexOutOfBounds]
    a[4] = 1;
     ^

Each finding gives the file, the line and the column, the severity, the
message and the identifier of the check (``[arrayIndexOutOfBounds]``). Fix the ``error`` and
``warning`` findings; read the ``style`` ones and fix them when they make the
code clearer. :ref:`sec-code-doc-checks` explains where to download the
results that GitHub Actions produces.

Questions to be reported to instructors
-------------------------------------------------

1. Explain the content of the `config.txt` file in the FAT32 partition of the uSDCARD of your RPI

2. How the I2C interface is enabled? Is there any change in the
   config.txt file?

3. Could you describe the commands used to compile a C/C++ program in
   Linux?

4. What is a library? What is the difference between a static and a
   shared library?

5. Summarize the utility of the `makefile` file and the make command.

6. What is the preferred utility to debug a C program in Linux?

7. How can you obtain the serial number of your Raspberry Pi? Is there
   any relation between the serial number and the MAC address?
