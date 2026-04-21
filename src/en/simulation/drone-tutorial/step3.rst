Step 3 — Flying with a gamepad
===============================================================

.. contents:: Contents
   :local:
   :depth: 2

Checking the gamepad
-------------------------------------------

Connect a two-stick gamepad such as the Logitech F310 shown here. You can also use the virtual joystick described below.

.. figure:: images/step3-1.jpg
   :width: 320px
   :align: center
   :alt: F310 controls

   F310 controls

On Ubuntu, test the device with these commands.

.. code-block:: bash

   sudo apt-get install joystick
   jstest /dev/input/js0

Move each stick and watch the Axes values. Press buttons to check the Buttons indicators. Finish with Ctrl+C.

.. note::

   Hardware mappings vary. The Joystick class normalises supported layouts, so a program may see different IDs from those printed by jstest.

Setting up the virtual joystick
-----------------------------------------------------------------

Disconnect the gamepad, which otherwise takes priority. Choose View → Show Views → Virtual Joystick.

.. figure:: images/step3-2.png
   :width: 320px
   :align: center
   :alt: Virtual Joystick view

   Virtual Joystick view

If the view covers messages, drag its tab to a separate area so both remain visible.

.. figure:: images/step3-3.png
   :width: 320px
   :align: center
   :alt: Controls alongside messages

   Controls alongside messages

Flight controller source
---------------------------------------------------

Save this listing as ``DroneController2.cpp`` beside the previous controller.

.. literalinclude:: src/drone/DroneController2.cpp
   :language: cpp

Compiling the flight controller
-----------------------------------------------------------------

Append these two lines to ``CMakeLists.txt`` and run ``make`` in the same build directory as in Step 2.

.. literalinclude:: src/drone/CMakeLists.txt
   :language: cmake
   :lines: 4-5

Replacing the previous module
-------------------------------------------------------------

In ``step2.cnoid`` set the existing controller’s module to ``DroneTutorial_DroneController2.so``. Save as ``step3.cnoid``.

Flying Drone
---------------------------

Start the simulation and hold the left stick down and inward for one second. When “Ready for takeoff.” appears, use the left stick for altitude and yaw and the right stick for horizontal motion.

Use the illustrated keys with the virtual joystick. Click inside its view to give it keyboard focus. Repeat this after working in another view.

.. figure:: images/step3-4.png
   :width: 320px
   :align: center
   :alt: Keyboard equivalents of the gamepad controls

   Keyboard equivalents of the gamepad controls

How the program works
---------------------------------------------

Headers
~~~~~~~~~~~~~~~~~~

SimplePilot handles pilot inputs and vehicle state. EigenUtil provides helpers including angle conversion.

Constants and scope
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The anonymous namespace holds the 80-degree tilt limit, input scales in ``delta`` and proportional and derivative gains in ``pgain`` and ``dgain``.

Stored data
~~~~~~~~~~~~~~~~~~~~~~~~~

Alongside the pilot and rotors, the controller stores height and attitude references in ``zref``, rate references in ``dzref`` and horizontal velocity targets in ``dxref``.

Initialisation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Select MODE2, locate ``Imu`` and ``FlightBattery`` by name and enable rotor input. Initialise the references from the starting height and attitude.

Control loop
~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Read the state and suppress stick input below 0.2 in magnitude.
#. For climb and yaw, compare the requested and measured rates.
#. For horizontal travel, compute the tilt required to reach the target velocity.
#. Check the arming gesture. While armed, combine the corrections with gravity compensation and distribute thrust among the four rotors.
#. Update thrust and torque and notify each rotor.

Factory entry point
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The factory macro now names ``DroneController2``.
