.. index:: LiftSample, Testing a hydrofoil

LiftSample Plugin
====================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Change wing angle as a vehicle moves forward and observe its vertical motion.

Set ``BUILD_LIFT_SAMPLES=ON`` when building Choreonoid. Required plugins include Body, CFD.

Testing a hydrofoil
----------------------

Open the following project with a wing-equipped underwater vehicle.

.. code-block:: text

   sample/Lift/LiftSample.cnoid

#. Confirm that WingController is under SimpleROV and that both CFD and Lift are under the simulator.
#. Start inside the fluid region. Check that joystick axis 1 moves both wings.
#. Move the wings while traveling forward and compare with the stationary case.

.. figure:: images/LiftSample-flow.svg
   :align: center
   :alt: How wing motion affects lift

   How wing motion affects lift

LiftSample plugin settings
------------------------------

LiftSimulatorItem reads the fluid density and the motion of the links carrying the wings.

.. index:: WingDevice

.. _device-wingdevice:

WingDevice node
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Attach this device to the link carrying the hydrofoil.

.. list-table:: WingDevice fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``WingDevice``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``symbol``
     - Shows a symbol in the Scene View. Defaults to ``true``.
   * - ``wingspan``
     - Distance between wing tips. Defaults to 1 m.
   * - ``chord_length``
     - Distance from the leading edge to the trailing edge. Defaults to 1 m.
   * - ``cl``
     - Lift coefficient. Defaults to 0.

The supplied LiftSimulatorItem calculates wing area by multiplying the X and Y dimensions of the bounding box of the link’s visual shape. It uses a lift coefficient of 0.1 times the angle of attack in degrees.

Operating notes
------------------

The vehicle needs forward velocity for this test. Check the CFD region, wing orientation and link names if lift is absent.


.. seealso::

   :doc:`/plugins/cfd-plugin`, :doc:`/plugins/joystick-adapter-plugin`
