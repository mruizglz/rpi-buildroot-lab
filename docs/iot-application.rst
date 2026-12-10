.. _ch-iot-application:

IoT application with Raspberry Pi
=================================

This chapter specifies the requirements of a small :term:`IoT` application
that uses the Raspberry Pi with the embedded Linux system you built with
:term:`Buildroot`, and gives some guidelines to implement it. All the
software used is licensed under the :term:`GPL`.

First you add a second sensor to the Raspberry Pi, the TCS34725 colour
sensor (:ref:`sec-tcs34725`). Then the application has three parts. The
first two are mandatory and the third one is optional:

1. A :term:`UDP` client and server that exchange a *hello* message.
2. The client sends the data of the sensors to the server, which computes
   statistics.
3. Integration with the ThingsBoard IoT platform using :term:`MQTT`.

Elements needed
---------------

- The :term:`host PC` with Ubuntu 24.04 LTS: the lab PC with Ubuntu or the
  Ubuntu virtual machine (see :ref:`sec-start-vm`).
- A Raspberry Pi and its accessories, available at the laboratory.
- The embedded Linux system built with Buildroot (:ref:`ch-buildroot`) and the
  cross-compiling and debugging environment of VS Code (:ref:`ch-vscode`).
- The accelerometer program of Lab 1, and the colour sensor program of the
  first section of this chapter.
- Basic knowledge of Linux commands (:ref:`ch-ubuntu-basics`).

.. tip::

   Keep both programs in your git :term:`repository`, for example in
   ``src/iot-client/`` and ``src/iot-server/``, and :term:`commit` your work
   at the end of each part.

.. _sec-tcs34725:

Integration of a colour sensor (TCS34725) with Raspberry Pi
-----------------------------------------------------------

The TCS34725 is a colour sensor with four photodiode channels: **clear**
(all the visible light), **red**, **green** and **blue**. Each channel has
its own 16-bit analog-to-digital converter (:term:`ADC`), and an infrared
blocking filter makes the colour measurement more accurate. It is connected
to the same :term:`I2C` bus as the accelerometer, at the fixed address
**0x29**. Most modules also include a white LED that lights the object being
measured.

Specifications
^^^^^^^^^^^^^^

Investigate the functions and commands needed and implement a C/C++ program
that meets the following requirements:

1. Configure the integration time and the gain of the sensor, and explain in
   the report the values you chose.

2. Show the four raw values (clear, red, green and blue) and the colour as
   :term:`RGB` values from 0 to 255.

3. Show a new reading every 3 seconds.

4. If the sensor cannot be opened or does not answer, show a clear error
   message and end with an error code.

Write the program in a new folder of your repository, ``src/color-tcs/``,
with its own ``Makefile`` (you can start from the one in ``src/accel-mpu/``),
cross-compile it and debug it on your Buildroot system as in Lab 4. Commit
your work: in the second part of the project this program becomes the colour
module of the IoT client.

Connecting the sensor
^^^^^^^^^^^^^^^^^^^^^

Both sensors share the I2C bus: the same four signals (3.3 V, GND, SDA and
SCL) go to both modules. The easiest way is a breadboard, as in
:numref:`fig-i2c-breadboard`. In a breadboard, the five holes of each column
(a to e, and f to j) are connected, and each rail is connected along the
board. Plug each module in row *e*, so that every pin has its own column, and
use jumper wires:

1. Header pin 1 (3.3 V) to the **+** rail, and a GND pin of the header (pin
   6, 9 or any other GND pin; the figure uses pin 9) to the **−** rail.
2. From the column of the VCC/VIN pin of each module to the **+** rail, and
   from the column of its GND pin to the **−** rail.
3. Header pin 3 (SDA) and pin 5 (SCL) to the SDA and SCL columns of the
   accelerometer.
4. From the SDA and SCL columns of the accelerometer to the SDA and SCL
   columns of the colour sensor.

.. figure:: diagrams/17-i2c-breadboard-wiring.drawio.svg
   :name: fig-i2c-breadboard
   :width: 100%
   :align: center

   Connection of the accelerometer and the colour sensor to the 40-pin header
   through a breadboard (400 tie points, 30 columns).

.. list-table:: Connection of the TCS34725 module
   :name: tcs-wiring
   :header-rows: 1
   :widths: 2 3 5

   * - Sensor pin
     - Raspberry Pi pin
     - Notes
   * - VIN
     - Pin 1 (3.3 V)
     - Power supply of the module
   * - GND
     - Pin 6, 9 or any other GND pin
     -
   * - SDA
     - Pin 3 (GPIO2, SDA1)
     - I2C data, shared with the accelerometer
   * - SCL
     - Pin 5 (GPIO3, SCL1)
     - I2C clock, shared with the accelerometer
   * - 3V3
     - Not connected
     - Output of the regulator of the module
   * - INT
     - Not connected
     - Interrupt output (not used in this lab)
   * - LED
     - Not connected
     - The LED is on while this pin is not connected; connect it to GND to
       turn it off

.. warning::

   Connect and disconnect the sensors with the Raspberry Pi turned off. The
   order of the pins changes from one module to another: follow the names
   printed on your module.

Checking the sensor from the terminal
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

    $ i2cdetect -y 1               # both sensors: 29 (colour) and 68 (accelerometer)
    $ i2cget -y 1 0x29 0x92        # ID register (0x12) with the command bit: 0x44

On your Buildroot system, ``i2cdetect`` and ``i2cget`` are in the package
``i2c-tools`` (*Target packages → Hardware handling → i2c-tools*); the
``/dev/i2c-1`` device needs the kernel option you enabled in Lab 3.

Note that the register is read as ``0x92`` and not as ``0x12``: the next
section explains why. Once your program has enabled the sensor, you can
also read the clear channel from the terminal with
``i2cget -y 1 0x29 0xb4 w``.

Registers you need
^^^^^^^^^^^^^^^^^^

**The command byte.** Every access to the TCS34725 starts with a *command
byte* that contains the register address. Its bit 7 (``CMD``) must always be
1, and bits 6 and 5 select how the following bytes are handled:

.. list-table:: Command byte of the TCS34725
   :name: tcs-command
   :header-rows: 1
   :widths: 2 2 6

   * - Bits
     - Value
     - Meaning
   * - 7 (CMD)
     - 1
     - Always 1. Without it the sensor does not use the byte as a register
       address
   * - 6:5 (TYPE)
     - 00
     - *Repeated byte*: every byte read or written uses the same register.
       Command byte = 0x80 | register
   * -
     - 01
     - *Auto-increment*: each byte goes to the next register. Command
       byte = 0xA0 | register. Use it to read several registers at once
   * - 4:0 (ADDR)
     - 0x00 to 0x1B
     - Address of the register

For example, to write the ENABLE register (0x00), send the bytes ``0x80`` and
the value; to read the ID register (0x12), write ``0x92`` and then read one
byte.

:numref:`tcs-registers` lists the registers used in this lab. Look them up
in the *TCS3472 Color Light-to-Digital Converter* datasheet of the
manufacturer (ams OSRAM) to understand each bit.

.. list-table:: TCS34725 registers used in this lab
   :name: tcs-registers
   :header-rows: 1
   :widths: 2 2 7

   * - Address
     - Name
     - Use
   * - 0x00
     - ENABLE
     - Bit 0 (PON) turns the oscillator on; bit 1 (AEN) starts the colour
       measurements. The sensor starts with both bits at 0. Set PON first,
       wait at least 2.4 ms, then set AEN
   * - 0x01
     - ATIME
     - Integration time of each measurement: (256 − ATIME) × 2.4 ms. It also
       sets the maximum count of the channels: (256 − ATIME) × 1024, up to
       65535
   * - 0x0F
     - CONTROL
     - Bits 1:0 (AGAIN): gain of 1×, 4×, 16× or 60×
   * - 0x12
     - ID
     - Identifies the sensor. Reads 0x44 for the TCS34725
   * - 0x13
     - STATUS
     - Bit 0 (AVALID) is 1 when a complete measurement is available
   * - 0x14 to 0x1B
     - CDATAL, CDATAH … BDATAL, BDATAH
     - Clear, red, green and blue: eight bytes, two per channel

.. list-table:: Examples of integration times
   :name: tcs-atime
   :header-rows: 1
   :widths: 2 3 3

   * - ATIME
     - Integration time
     - Maximum count
   * - 0xFF
     - 2.4 ms
     - 1024
   * - 0xF6
     - 24 ms
     - 10240
   * - 0xD5
     - 101 ms
     - 43008
   * - 0xC0
     - 154 ms
     - 65535
   * - 0x00
     - 700 ms
     - 65535

Each channel is a 16-bit unsigned number sent as two bytes, **low byte
first** (the opposite of the accelerometer). Read the eight bytes in a
single transaction with the auto-increment command byte ``0xB4``
(0xA0 | 0x14), for example with ``ioctl(I2C_RDWR)``: a write message with the
command byte and a read message of eight bytes.

A long integration time and a high gain measure dim light better, but the
channels saturate (reach the maximum count) with bright light. To convert
the raw values to RGB from 0 to 255, a simple method is to divide each colour
by the clear channel: R = 255 × red / clear, and the same for green and
blue.

.. tip::

   With the LED on and a white sheet of paper in front of the sensor, red,
   green and blue should be similar. With a red object, the red channel
   should be clearly the highest.

Suggested improvements
^^^^^^^^^^^^^^^^^^^^^^

- **Saturation.** Detect when the clear channel reaches the maximum count,
  and reduce the gain or the integration time automatically.

- **White balance.** Measure a white sheet of paper at start-up and use
  those values to correct the following readings.

- **Wait for valid data.** Read STATUS and only read the channels when
  AVALID is 1.

- **Stop with Ctrl+C**, as in the accelerometer program.

Question
^^^^^^^^

The accelerometer and the colour sensor are connected to the same SDA and SCL
lines. How does each sensor know that a message is for it? What would happen
if two devices had the same address?

First part: UDP server-client *hello world* (mandatory)
-------------------------------------------------------

Create two C/C++ projects: *IOTServer* and *IOTClient*.

- **IOTClient** runs on the Raspberry Pi. Cross-compile and debug it as
  explained in :ref:`ch-vscode`.
- **IOTServer** runs on the host PC (Ubuntu, x86_64), so it needs no
  additional configuration: compile it with the ``gcc`` of Ubuntu.

Review the details of the UDP/IP C API in the course slides [IoTAppRPI]_ and
implement a first version of the IoT application:

1. Once started, the server waits for a single message from the Raspberry
   Pi.
2. The Raspberry Pi sends the message ``Hello Server``.
3. When the server receives it, it checks and prints the message. If the
   message is ``Hello Server``, the server replies ``Hello RPI``; otherwise,
   it replies ``Wrong Message``. After sending the reply, the server closes
   the socket.
4. The client waits for the reply of the server, prints it and closes the
   socket.

.. admonition:: Questions

   - What are the IP address and the port of the server?
   - Is the address of the server dynamic or static? Can it be changed?
   - What information about the server configuration must be given to the
     client application?
   - What libraries do the client and the server applications need?

Second part: sensors integration (mandatory)
--------------------------------------------

Add the source code you developed in the previous labs to the client project
as a module: a header file plus a source file. The module must provide the
functions that the client calls to read the sensors. Add those calls to the
client (``UDPClient.c``) to meet the following requirements:

- The sensors (acceleration and colour) are sampled at 1 sample per second.
- Every 10 seconds, the client sends to the server the data collected during
  the last 10 seconds: the acceleration on the three axes and the RGB values.

.. hint::

   Think carefully about how to format the data before sending it. The server
   must be able to parse it without losing information and without confusing
   the data of one variable with another.

Then modify the server application:

- Parse and print the data received from the client, and send an
  acknowledgement message to the client.
- Every 10 seconds, calculate and print the mean, maximum, minimum and
  standard deviation of the data received.

.. hint::

   The times for sampling, communication and statistics are fixed and agreed
   between the server and the client. This adds a coordination between them
   that could be avoided. For example, could you implement the server and the
   client so that the server does not need to know which parameters it
   receives, or how many samples each datagram contains?

Third part: integration with ThingsBoard (optional)
---------------------------------------------------

In this part, your application on the Raspberry Pi sends its data to
ThingsBoard, an open-source IoT platform that stores the data and shows it in
dashboards. The Raspberry Pi publishes the data with :term:`MQTT`, using the
``mosquitto_pub`` client.

1. Install ThingsBoard on the Ubuntu host PC following its installation guide
   [ThingsInstall]_. Do not install the Mosquitto client on Ubuntu.

2. Add the Mosquitto client to the embedded Linux system. In ``output``, run
   ``make menuconfig``, select *Target packages → Networking applications →
   mosquitto*, then save and commit the configuration
   (:ref:`sec-configure-git`):

   .. code-block:: bash

      $ make savedefconfig
      $ cd ..
      $ git diff
      $ git commit -am "iot: add the mosquitto client"
      $ cd output
      $ make

   The package always installs the clients ``mosquitto_pub`` and
   ``mosquitto_sub``; the broker is a separate option that you do not need.

3. Write the new image to the microSD card, boot the Raspberry Pi and check
   that the Mosquitto client works with ``mosquitto_pub`` [ThingsGS]_.

4. To simplify the integration, make your application on the Raspberry Pi
   call ``mosquitto_pub`` with the C function ``system()`` to send the data
   to ThingsBoard on the host PC.

5. In ThingsBoard, create the device and a dashboard that displays the
   values of your variables.

References
----------

.. [IoTAppRPI] M. Ruiz. *IoT Application with Raspberry Pi*, course slides.
   https://github.com/mruizglz/upm-rpi/releases/download/1/UPMRPI-project2-iot.pdf

.. [ThingsInstall] ThingsBoard. *Installing ThingsBoard CE on Ubuntu Server*.
   https://thingsboard.io/docs/user-guide/install/ubuntu/

.. [ThingsGS] ThingsBoard. *Getting started guide: connect a device with
   MQTT (Linux)*.
   https://thingsboard.io/docs/getting-started-guides/helloworld/?connectdevice=mqtt-linux
