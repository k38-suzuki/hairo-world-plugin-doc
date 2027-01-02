.. index:: SimpleCollider, Placing an effect region

SimpleCollider Plugin
========================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

A collider tests whether a point lies inside a shape. A region can enable underwater propulsion without acting as a physical wall.

Required plugins include Body.

Placing an effect region
---------------------------

This example uses **Tank.cnoid**. Place a box 1 m ahead of Tank along the positive X axis, centered 0.5 m above the floor.

#. Select World and use File - New to create a MultiCollider. Name it Gate1 and choose No effect to inspect the shape first.
#. Check the item to display it. Set the collider type to Box.
#. Enter ``-1 -0.5 0.5`` for position and ``1 1 1`` for size. The bottom now lies at height 0 m.
#. To apply an effect, create a region of the corresponding type, add the simulator item listed below and run.

.. figure:: images/MultiColliderItem.png
   :align: center
   :alt: Properties of a box without an effect

   Properties of a box without an effect

Shape and position of the MultiCollider item
--------------------------------------------------------------------------------------------

.. list-table:: Shape and position of the MultiCollider item
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Type
     - Effect chosen at creation. Available options depend on the loaded plugins.
   * - Position
     - Center coordinates X, Y and Z in meters, separated by spaces.
   * - Attitude
     - Roll, pitch and yaw in degrees, separated by spaces.
   * - Collider type
     - Box, cylinder or sphere.
   * - Size
     - Three full side lengths of a box in meters. The center-to-face distance is half the corresponding length.
   * - Radius
     - Sphere or cylinder radius, 0–999 m.
   * - Height
     - Axial length of a cylinder, 0–999 m.
   * - Show region
     - Shows the region shape by default. Hiding it leaves the effect and its indicators, such as flow arrows, active.
   * - Transparency
     - Sets the transparency of the region shape from 0 (opaque) to 1 (transparent). The default is 0.8.
   * - Collider color
     - Distinguishes regions visually without changing the effect or strength.

Choosing an effect
---------------------

.. list-table:: Regions and simulator items
   :header-rows: 1
   :widths: 28 32 40

   * - Type
     - Simulator item
     - Point tested
   * - CFD
     - CFDSimulatorItem
     - Origin of each link
   * - VFX
     - VFXVisionSimulatorItem
     - Camera position
   * - NEM
     - NetemSimulatorItem
     - Origin of the target body's root link

Shape and effect
-------------------

SimpleColliderItem supplies the basic shape. Normally create a MultiColliderItem. For example, to apply an image effect, move the robot until the camera itself is inside the box. Seeing the box through the camera is insufficient.

.. figure:: images/origin.svg
   :align: center
   :alt: Green region, blue body and test point. The origin determines entry.

   Green region, blue body and test point. The origin determines entry.

.. seealso::

   :doc:`/plugins/cfd-plugin`, :doc:`/plugins/wrs-session-plugin`, :doc:`/plugins/netem-plugin`, :doc:`/plugins/vfx-plugin`
