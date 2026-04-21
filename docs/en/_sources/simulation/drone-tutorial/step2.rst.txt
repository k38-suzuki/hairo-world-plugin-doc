Step 2 — Writing a controller
=============================================================

.. contents:: Contents
   :local:
   :depth: 2

Choosing an interface
---------------------------------------------

Make the rotors counteract gravity. Use the C++ SimpleController interface to build a shared library that Choreonoid calls at each simulation step.

The first controller
-------------------------------------------

.. literalinclude:: src/drone/DroneController1.cpp
   :language: cpp

Creating a working directory
-----------------------------------------------------------

Create ``ext/drone`` in the Choreonoid source tree and save the listing as ``DroneController1.cpp`` there. To keep the directory elsewhere, supply its path in CMake’s ``ADDITIONAL_EXT_DIRECTORIES``.

Building with Choreonoid
---------------------------------------------------

Include the new directory in the Choreonoid build as follows.

Build settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Create ``CMakeLists.txt`` beside the source. The first line names the module and file. The second links the CFD plugin that supplies Rotor.

.. literalinclude:: src/drone/CMakeLists.txt
   :language: cmake
   :lines: 1-2

Compiling the module
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From the Choreonoid source directory, run the following for a separate ``build`` directory.

.. code-block:: bash

   cd build
   cmake ..
   make

For an in-source build, run ``cmake .`` and ``make`` there. Check for ``DroneTutorial_DroneController1.so`` in ``lib/choreonoid-x.x/simplecontroller`` for your version.

Adding the controller item
-------------------------------------------------------

In the first project, select Drone and create a Simple Controller from File → New. Its parent body is the target.

.. figure:: images/step2-1.png
   :width: 320px
   :align: center
   :alt: Controller attached to Drone

   Controller attached to Drone

Selecting the module
-------------------------------------------

Open the file chooser for Controller module, select the shared library and save the project as ``step2.cnoid``.

.. figure:: images/step2-2.png
   :width: 320px
   :align: center
   :alt: Module selection field

   Module selection field

Testing the controller
-----------------------------------------------

Start from the initial state and compare with Step 1. When level, the four rotors together balance the weight and maintain the starting height.

How the program works
---------------------------------------------

Controller class
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Derive from SimpleController. Implement ``initialize`` for startup and ``control`` for each cycle.

Headers
~~~~~~~~~~~~~~~~~~

Include ``cnoid/Rotor`` for the devices and ``cnoid/SimpleController`` for the controller interface.

Stored data
~~~~~~~~~~~~~~~~~~~~~~~~~

Keep the body in ``ioBody`` and the four device pointers in ``rotor``.

Initialisation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Look up each device by its model name with ``findDevice``, starting at the front right. Call ``enableInput`` for each one.

Control loop
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Multiply the total mass by 9.80665 and divide by four for the thrust per rotor. Alternate the torque signs and signal each update with ``notifyStateChange()``.

Factory entry point
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The class named in ``CNOID_IMPLEMENT_SIMPLE_CONTROLLER_FACTORY`` determines which controller the loader creates.
