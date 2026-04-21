Step 4 — Simulating and capturing camera images
=================================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Save a copy of the Step 3 project as ``step4.cnoid``.

The onboard camera
---------------------------------------

First look through the nose camera defined in Step 0. Then use a controller to retrieve the sensor image and write it to disk.

Switching viewpoints
-------------------------------------------

Open the camera selector on the scene bar. It lists the system perspective and orthographic views along with cameras on visible models.

.. figure:: images/step4-1.png
   :width: 320px
   :align: center
   :alt: Camera selector

   Camera selector

Select **Camera - Drone**. Start the simulation and fly to see the view follow the aircraft.

.. figure:: images/step4-2.png
   :width: 320px
   :align: center
   :alt: View from the nose camera

   View from the nose camera

Create a second scene with View → Generate View → Scene. Click the original view and choose **Perspective - System**. Focus the new view and select **Camera - Drone**.

.. figure:: images/step4-3.png
   :width: 320px
   :align: center
   :alt: Onboard view at left and external view at right

   Onboard view at left and external view at right

Generating sensor images
---------------------------------------------------

Stop the run. Use File → New to create a Sensor Visualizer under Drone and a GL Vision Simulator under AISTSimulator.

.. figure:: images/step4-4.png
   :width: 320px
   :align: center
   :alt: Sensor and simulator hierarchy

   Sensor and simulator hierarchy

.. figure:: images/step4-4-2.png
   :width: 320px
   :align: center
   :alt: Camera settings

   Camera settings

Check Camera under the visualizer. Set **Record vision data** on the GL Vision Simulator to true. During a run the simulated sensor now receives image frames.

Image capture source
-------------------------------------------

Save this file as ``CameraController.cpp``.

.. literalinclude:: src/drone/CameraController.cpp
   :language: cpp

Append the following line to ``CMakeLists.txt`` and run ``make`` in the build directory.

.. literalinclude:: src/drone/CMakeLists.txt
   :language: cmake
   :lines: 7-7

Attaching the camera controller
-----------------------------------------------------------------

Keep the flight controller and add another Simple Controller under Drone. Assign ``DroneTutorial_CameraController.so`` to it and save the project.

.. figure:: images/step4-5.png
   :width: 320px
   :align: center
   :alt: Flight and capture controllers

   Flight and capture controllers

Taking and viewing a picture
-----------------------------------------------------------

Start the simulation. Press B on the gamepad or virtual joystick, or Circle on a PlayStation controller. Look for this confirmation in the Message view.

.. code-block:: text

   The image of Camera has been saved to "Camera.png".

Open the picture in the directory where Choreonoid was started. For example, on Ubuntu with eog, run

.. code-block:: bash

   eog Camera.png

How capture works
-------------------------------------

At startup, locate Camera and call ``enableInput``. Each cycle, compare the previous and current button states. On a new press, read ``constImage()``. Save a nonempty frame using the device name with a ``.png`` suffix.

.. note::

   When writing data to a device, call ``notifyStateChange()`` after changing its state.
