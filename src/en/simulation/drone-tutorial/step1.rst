Step 1 — Preparing a simulation project
=================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Starting Choreonoid
-----------------------------------------

Run this command in the build directory. For an in-source build this is the source directory itself.

.. code-block:: bash

   bin/choreonoid

Choose File → New → World and click Generate. The models in this simulation will belong to World.

.. figure:: images/step1-1.png
   :width: 320px
   :align: center
   :alt: New world

   New world

Loading Drone
-----------------------------

Select World and use File → Load to open ``drone.body`` as a body. Drag Drone under World if necessary.

.. figure:: images/step1-2.png
   :width: 320px
   :align: center
   :alt: Drone under World

   Drone under World

Check Drone and adjust the viewpoint to inspect the model.

.. figure:: images/step1-3.png
   :width: 320px
   :align: center
   :alt: Drone in the scene

   Drone in the scene

Adding the floor
-----------------------------------

Select World again and load ``share/model/misc/floor.body`` from the Choreonoid installation in the same way.

.. figure:: images/step1-4.png
   :width: 320px
   :align: center
   :alt: Drone and Floor in the tree

   Drone and Floor in the tree

Check Floor to display the blue surface at Z = 0. Hiding its geometry leaves the floor in the simulation while it belongs to World.

.. figure:: images/step1-5.png
   :width: 320px
   :align: center
   :alt: Visible floor

   Visible floor

Adding the simulator
-------------------------------------------

With World selected, create an AIST Simulator from File → New. Drone, Floor and AISTSimulator should be siblings.

.. figure:: images/step1-6.png
   :width: 320px
   :align: center
   :alt: AIST simulator placement

   AIST simulator placement

Body properties
---------------------------------

Select Drone. Double-click the Self-collision detection value in the property view and choose true to check for contact between links of the aircraft.

.. figure:: images/step1-7.png
   :width: 320px
   :align: center
   :alt: Properties of Drone

   Properties of Drone

Creating a fluid region
-------------------------------------------------

Select World, choose File → New → MultiCollider and select CFD. This item bounds a region of air or water. Leave it checked to include it in the calculation.

.. figure:: images/step1-7-2.png
   :width: 320px
   :align: center
   :alt: MultiCollider for CFD

   MultiCollider for CFD

.. note::

   Where two regions overlap, the lower item in the tree takes precedence.

Fluid region properties
-------------------------------------------------

.. list-table:: MultiCollider settings
   :header-rows: 1
   :widths: 32 27 41

   * - Property
     - Default
     - Meaning
   * - Density
     - 0.0
     - Fluid density (kg/m³)
   * - Viscosity
     - 0.0
     - Dynamic viscosity (Pa·s)
   * - Steady Flow
     - 0, 0, 0
     - Applied force components (N)
   * - Shape
     - Box
     - Box, cylinder or sphere
   * - Size
     - 1, 1, 1
     - Box dimensions (m)
   * - Radius
     - 1.0
     - Cylinder or sphere radius (m)
   * - Height
     - 1.0
     - Cylinder height (m)
   * - Position
     - 0, 0, 0
     - Centre coordinates (m)
   * - RPY
     - 0, 0, 0
     - Roll, pitch and yaw in degrees
   * - Diffuse Color
     - 0, 0, 0
     - Red, green and blue components
   * - Transparency
     - 0
     - Transparency of the region

Choose Box and enter ``100 100 100`` for Size to cover a cube 100 m across.

.. figure:: images/step1-7-3.png
   :width: 320px
   :align: center
   :alt: Sizing the region

   Sizing the region

Adding a sub-simulator
-----------------------------------------------

Select AISTSimulator and create a CFD Simulator from File → New. It computes fluid forces and rotor thrust.

.. figure:: images/step1-7-4.png
   :width: 320px
   :align: center
   :alt: CFDSimulator under AISTSimulator

   CFDSimulator under AISTSimulator

Saving the project
---------------------------------------

Use File → Save Project As to create ``step1.cnoid``. Use the Save button to keep later changes.

.. figure:: images/step1-8.png
   :width: 320px
   :align: center
   :alt: Save button

   Save button

Starting the run
-----------------------------------

Press Start on the simulation bar. With no thrust yet, Drone drops and comes to rest on the floor.

.. figure:: images/step1-9.png
   :width: 320px
   :align: center
   :alt: Start button

   Start button

Stopping the run
-----------------------------------

Click Stop before editing the next project.

.. figure:: images/step1-11.png
   :width: 320px
   :align: center
   :alt: Stop button

   Stop button
