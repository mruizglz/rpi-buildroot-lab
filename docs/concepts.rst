Concept diagrams
================

These diagrams summarise each step of the course. Each lab chapter refers to
the diagrams it uses; this page collects them all in course order.

.. note::

   The diagrams are generated from ``docs/diagrams/make_diagrams.py``. To change
   one, edit that script, run ``python3 make_diagrams.py`` inside
   ``docs/diagrams/`` and :term:`commit` both the script and the ``.svg`` files.

The big picture
---------------

.. figure:: diagrams/00-overview-host-target.svg
   :name: fig-overview
   :width: 100%
   :align: center

   :term:`Host PC <host PC>` and Raspberry Pi: what runs where and how they are connected.

.. figure:: diagrams/01-lab-roadmap.svg
   :name: fig-roadmap
   :width: 100%
   :align: center

   Course roadmap: each lab ends with a git :term:`tag` in the student :term:`repository`.

Lab 0: shell and git
--------------------

.. figure:: diagrams/02-git-basics.svg
   :name: fig-git-basics
   :width: 100%
   :align: center

   The three git steps (add, commit, push) and the commands to check your work.

Lab 1: Raspberry Pi OS and the sensor
-------------------------------------

.. figure:: diagrams/03-i2c-sensor-stack.svg
   :name: fig-i2c-stack
   :width: 100%
   :align: center

   From your C program to the accelerometer through the :term:`kernel` :term:`I2C` drivers.

.. figure:: diagrams/15-vscode-remote-ssh.svg
   :name: fig-vscode-remote-all
   :width: 100%
   :align: center

   VS Code Remote-SSH with Raspberry Pi OS: the window on the PC, everything else on the Pi.

Lab 2: first Buildroot image
----------------------------

.. figure:: diagrams/04-buildroot-pipeline.svg
   :name: fig-buildroot-pipeline
   :width: 100%
   :align: center

   The eight steps :term:`Buildroot` runs to turn the :term:`defconfig` into ``sdcard.img``.

.. figure:: diagrams/05-output-folders.svg
   :name: fig-output-folders
   :width: 100%
   :align: center

   What each folder inside ``output/`` contains.

.. figure:: diagrams/06-sdcard-layout.svg
   :name: fig-sdcard-layout
   :width: 100%
   :align: center

   The two partitions of ``sdcard.img``, their names on each side, and how to
   write the card safely.

.. figure:: diagrams/07-serial-console-wiring.svg
   :name: fig-serial-wiring
   :width: 100%
   :align: center

   Wiring the USB-TTL adapter to the Raspberry Pi header for the serial console.

.. figure:: diagrams/08-rpi4-boot-sequence.svg
   :name: fig-boot-sequence
   :width: 100%
   :align: center

   Boot sequence of the Raspberry Pi 4, from power-on to the login :term:`prompt`.

Lab 3: make it yours
--------------------

.. figure:: diagrams/09-config-git-loop.svg
   :name: fig-config-loop
   :width: 100%
   :align: center

   The menuconfig, savedefconfig, diff and commit loop.

.. figure:: diagrams/10-network-bring-up.svg
   :name: fig-network
   :width: 100%
   :align: center

   How Ethernet and Wi-Fi are brought up at boot.

.. figure:: diagrams/14-traceability.svg
   :name: fig-traceability
   :width: 100%
   :align: center

   Tracing an :term:`SD` card image back to the commit that built it.

Lab 4: cross-development
------------------------

.. figure:: diagrams/11-cross-development.svg
   :name: fig-cross-dev
   :width: 100%
   :align: center

   Build, deploy and debug cycle with VS Code, scp and gdbserver.

.. figure:: diagrams/16-vscode-cross-debug.svg
   :name: fig-vscode-cross-all
   :width: 100%
   :align: center

   VS Code configuration files for cross-compiling and what happens when you press F5.

Lab 5: package your application
-------------------------------

.. figure:: diagrams/12-package-your-app.svg
   :name: fig-package
   :width: 100%
   :align: center

   How a Buildroot :term:`package` recipe installs your program in the image.

Lab 6: kernel configuration
---------------------------

.. figure:: diagrams/13-kernel-config-fragment.svg
   :name: fig-kernel-fragment
   :width: 100%
   :align: center

   Keeping kernel configuration changes in a fragment under git.
