.. index:: LiftSample, Testing a hydrofoil

LiftSample Plugin
====================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Change wing angle as a vehicle moves forward and observe its vertical motion.

Set ``BUILD_LIFT_SAMPLE=ON`` when building Choreonoid. Required plugins include Body, CFD.

Testing a hydrofoil
----------------------

Open the following project with a wing-equipped underwater vehicle.

.. code-block:: text

   sample/Lift/project/LiftSample.cnoid

#. Confirm that WingController is under SimpleROV and that both CFD and Lift are under the simulator.
#. Start inside the fluid region. Check that joystick axis 1 moves both wings.
#. Move the wings while traveling forward and compare with the stationary case.

The supplied SimpleROV sets ``show_lift: true`` on both wings. Change the wing angle while moving forward and watch the cyan arrows. Playing back recorded device states also restores the lift directions.

.. figure:: images/LiftSample-flow.svg
   :align: center
   :alt: How wing motion affects lift

   How wing motion affects lift

Lift calculation by LiftSimulatorItem
--------------------------------------------------------------------------------------------

LiftSimulatorItem reads the fluid density and the motion of the links carrying the wings.

.. index:: WingDevice

.. _device-wingdevice:

WingDevice device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the body file’s ``links`` list, add the device to the ``elements`` list of the link carrying the hydrofoil.

.. list-table:: WingDevice device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``WingDevice``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``symbol``
     - Displays a translucent red box around the wing. Defaults to ``true``.
   * - ``show_lift``
     - Shows the direction of nonzero lift with a cyan arrow, independently of ``symbol``. Defaults to ``false``.
   * - ``wingspan``
     - Distance between wing tips. Defaults to 1 m.
   * - ``chord_length``
     - Distance from the leading edge to the trailing edge. Defaults to 1 m.
   * - ``cl``
     - Lift coefficient. Defaults to 0.

The supplied LiftSimulatorItem calculates wing area by multiplying the X and Y dimensions of the bounding box of the link’s visual shape. It uses a lift coefficient of 0.1 times the angle of attack in degrees.

.. seealso::

   :doc:`/plugins/cfd-plugin`, :doc:`/plugins/joystick-adapter-plugin`
