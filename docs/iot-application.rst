.. _ch-iot-application:

IoT application with Raspberry Pi
=================================

This chapter specifies the requirements of a small :term:`IoT` application
that uses the Raspberry Pi with the embedded Linux system you built with
:term:`Buildroot`, and gives some guidelines to implement it. All the
software used is licensed under the :term:`GPL`.

The application has three parts. The first two are mandatory and the third
one is optional:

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
- The programs that read the sensors, developed in the previous labs.
- Basic knowledge of Linux commands (:ref:`ch-ubuntu-basics`).

.. tip::

   Keep both programs in your git :term:`repository`, for example in
   ``src/iot-client/`` and ``src/iot-server/``, and :term:`commit` your work
   at the end of each part.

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
