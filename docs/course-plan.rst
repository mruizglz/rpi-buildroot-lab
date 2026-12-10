.. _ch-course-plan:

Course plan
===========

Classes are on **Wednesdays, from 8:30 to 11:30**, from 17 February to 26 May
2027: 13 sessions of 3 hours. *Week* is the week of the year, as in the
academic calendar of the school.

The course has three parts. Each lab ends with a git :term:`tag` in your
:term:`repository` (``lab0`` … ``lab4``); see :numref:`fig-roadmap`.

Part 1: Raspberry Pi and sensors
--------------------------------

.. list-table::
   :name: tab-plan-part1
   :header-rows: 1
   :widths: 10 8 13 69

   * - Session
     - Week
     - Date
     - Contents

   * - 1
     - 7
     - 17 Feb
     - Course presentation. Lab 0: Ubuntu, the terminal and git; your repository; SSH keys; lab log (:ref:`ch-ubuntu-basics`)

   * - 2
     - 8
     - 24 Feb
     - Lab 1: Raspberry Pi OS, SSH and serial console, VS Code Remote-SSH, C/C++ and ``make``. Git branches and collaboration

   * - 3
     - 9
     - 3 Mar
     - Lab 1: the I2C bus; MPU-6000 accelerometer (Project I)


Part 2: Embedded Linux with Buildroot
-------------------------------------

.. list-table::
   :name: tab-plan-part2
   :header-rows: 1
   :widths: 10 8 13 69

   * - Session
     - Week
     - Date
     - Contents

   * - 4
     - 10
     - 10 Mar
     - Lab 2: Buildroot configuration in git, first build, SD card, boot and serial console (:ref:`ch-buildroot`)

   * - 5
     - 11
     - 17 Mar
     - Lab 3: Ethernet, Wi-Fi, root filesystem overlay, kernel configuration, traceability of the image

   * - —
     - 12
     - 24 Mar
     - *No class: Easter*

   * - —
     - 13
     - 31 Mar
     - *No class: Tuesday timetable*

   * - 6
     - 14
     - 7 Apr
     - Lab 4: cross-compiling and remote debugging with VS Code and ``gdbserver`` (:ref:`ch-vscode`)

   * - 7
     - 15
     - 14 Apr
     - **Project work verification and student presentations** (Project II)


Part 3: IoT application
-----------------------

.. list-table::
   :name: tab-plan-part3
   :header-rows: 1
   :widths: 10 8 13 69

   * - Session
     - Week
     - Date
     - Contents

   * - 8
     - 16
     - 21 Apr
     - **Written exam (45 min)**. Presentation of the IoT project (:ref:`ch-iot-application`)

   * - 9
     - 17
     - 28 Apr
     - TCS34725 colour sensor: registers, integration time and gain (:ref:`sec-tcs34725`)

   * - 10
     - 18
     - 5 May
     - IoT application: UDP client and server (*hello world*)

   * - 11
     - 19
     - 12 May
     - IoT application: sensor data over UDP; statistics on the server every 10 s

   * - 12
     - 20
     - 19 May
     - IoT application: ThingsBoard and MQTT (optional); integration and tests

   * - 13
     - 21
     - 26 May
     - **Project evaluation: public presentations** (Project III)


.. note::

   Read the chapter of each lab **before** the session, and install what it
   asks for: the time in the laboratory is for the work with the Raspberry Pi.
   Write your lab log (``docs/lablog.rst`` of your repository) at the end of
   every session.
