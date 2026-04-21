.. index:: JoystickAdapter, Starting and stopping with a gamepad

JoystickAdapter Plugin
=========================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Check the input received by the computer and choose how the gamepad controls the simulation.

Required plugins include Body.

Starting and stopping with a gamepad
---------------------------------------

This example uses **Tank.cnoid**. The left stick drives Tank and the right stick turns the turret. First test the simulation controls.

#. Connect the gamepad and select it in Tools - Joystick Tester. Move each axis and press and release each button.
#. Open the Simulation view. Its left button corresponds to SELECT and the right to START. Set Options - Joystick to Off and try the regular toolbar first.
#. Select Full Control. Press START while stopped, again during the run and once more to resume.
#. Press SELECT to stop. Check the available actions in the view.

.. figure:: images/tester.png
   :align: center
   :alt: Joystick Tester before device selection

   Joystick Tester before device selection

.. figure:: images/SimulationStateView.png
   :align: center
   :alt: Simulation view with gamepad control off

   Simulation view with gamepad control off

.. list-table:: Control modes
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Off
     - Leaves start and stop operations to the standard controls.
   * - Full Control while stopped
     - START runs from the initial pose. SELECT runs from the current pose.
   * - Full Control while running
     - START toggles pause and resume. SELECT stops the run.
   * - Start / Stop Only
     - START toggles start and stop. Save your work first because SELECT closes the main window.
   * - Supported / unsupported
     - Indicates whether a mapping exists for the device.

Additional virtual joystick keys
-----------------------------------

.. list-table:: Keyboard assignments
   :header-rows: 1
   :widths: 31 69

   * - Keys
     - Input
   * - Q / P
     - Left and right triggers
   * - W / O
     - Left and right shoulder buttons
   * - V / N
     - Left and right stick clicks
   * - R / U
     - SELECT and START
   * - Space
     - Logo button

Operating notes
------------------

Check the connection and access permissions. The default device for starting is /dev/input/js0. If the tester responds but the robot stays still, check the controller and its input device in the project.


.. seealso::

   :doc:`/plugins/ally-plugin`, :doc:`/plugins/joystick-action-plugin`
