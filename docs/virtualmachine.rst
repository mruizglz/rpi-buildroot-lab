Appendix A. Preparing the Ubuntu virtual machine
================================================

You only need this chapter if you work in an Ubuntu virtual machine that you
prepare yourself, for example on your own laptop. In the laboratory, the lab
PC with Ubuntu and the virtual machine on its Desktop are already prepared.

Download VMware Workstation Player.
-----------------------------------

The software can be downloaded from this `link <https://support.broadcom.com/group/ecx/productdownloads?subfamily=VMware+Workstation+Pro>`_. Follow the instructions to set up the application on your computer.

Installing Ubuntu 24.04 LTS as a virtual machine.
-------------------------------------------------

.. note::
   It is mandatory to install Ubuntu 24.04 :term:`LTS` (its latest point release). Use this link to download it
   `http://ftp.rediris.es/sites/releases.ubuntu.com/noble <http://ftp.rediris.es/sites/releases.ubuntu.com/noble>`_ 
   

The first step is to download Ubuntu. You will download an
ISO image with this Linux operating System. Run WMware player and install
Ubuntu using the VMWare player instructions. Select the *Typical* configuration and 
reserve at least 100G/150G for the hard disk.
In the hardware configuration select 8GByte of :term:`RAM`, if possible 4 processors, and the :term:`USB` 3.1 support.
The installation time will be half an hour, more or less, depending on
your computer. Moving a virtual machine from one computer to another is
a time-consuming task; therefore, take this into account to minimize the
development time.

Installing synaptic
-------------------

If you need to install software packages, you can do it using the linux
terminal command *apt-get*. Another alternative process is the use of the
synaptic utility. In order to use it, you need to install it using this
command:

.. code-block:: bash

   $ sudo apt-get install synaptic

Once installed, you can search and execute the synaptic program. When
you click two times over the package, it will show all the dependent
packages that would be installed (see :numref:`synaptic`).

.. figure:: rpi/media/image32.png
   :width: 6.69375in
   :height: 3.32431in
   :align: center
   :name: synaptic

   Synaptic window

Installing the serial terminal programs
---------------------------------------

You need to execute:

.. code-block:: bash

   $ sudo apt-get install picocom putty
   $ sudo usermod -aG dialout $USER

The second command gives your user access to the serial ports, so the
terminal programs do not need `sudo`. Log out and log in again to apply it.

Installing packages for supporting Buildroot.
---------------------------------------------

Using buildroot requires some software packages that have to be
installed in the :term:`VM`. These are listed in the
`Buildroot manual <https://buildroot.org/downloads/manual/manual.html#requirement>`_.
Install them with:

.. code-block:: bash

   $ sudo apt-get install build-essential git libncurses-dev file wget cpio unzip rsync bc

Installing packages supporting Eclipse
--------------------------------------

Follow the instructions of this `link <https://ubuntuhandbook.org/index.php/2021/05/install-eclipse-ide-ubuntu-21-04-20-04/>`_ to install Eclipse.
Use the Eclipse C/C++ or the Eclipse for Embedded C/C++ developers. 
