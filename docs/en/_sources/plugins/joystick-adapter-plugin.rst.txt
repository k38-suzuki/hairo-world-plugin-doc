.. index:: JoystickAdapter, Starting and stopping with a gamepad

JoystickAdapter Plugin
=========================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Test gamepad input and start or stop a simulation. You can also control a robot with the keyboard or mouse and record and replay the inputs.

Required plugins include Body.

Starting and stopping with a gamepad
---------------------------------------

This example uses **Tank.cnoid**. The left stick drives Tank and the right stick turns the turret. First test the simulation controls.

#. Connect the gamepad and select it in Tools - Joystick Tester. Move each axis and press and release each button.
#. Open the Simulation State view. Its left button corresponds to SELECT and the right to START. Set Options - Joystick to Off and try the regular toolbar first.
#. Select Full Control. Press START while stopped, again during the run and once more to resume.
#. Press SELECT to stop. Check the available actions in the view.

.. figure:: images/tester.png
   :align: center
   :alt: Joystick Tester before device selection

   Joystick Tester before device selection

.. figure:: images/SimulationStateView.png
   :align: center
   :alt: Simulation State view with gamepad control off

   Simulation State view with gamepad control off

Gamepad control modes in Joystick options
--------------------------------------------------------------------------------------------

Select a mode under Options - Joystick. Use the Joystick Tester dialog to check inputs and the Simulation State view to operate the on-screen buttons.

.. list-table:: Gamepad control modes in Joystick options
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

Controlling a robot with the Virtual Joystick dialog
--------------------------------------------------------------------------------------------

Choose Tools - Virtual Joystick. This opens a dialog separate from the standard Virtual Joystick view. For a controller that uses the default joystick, open the dialog before starting the simulation.

With the dialog active, hold E. The E button lights up and the left stick moves up. Holding the on-screen button with the mouse gives the same input. Release the key or button, or switch windows, to clear the input.

.. list-table:: Key assignments in the Virtual Joystick dialog
   :header-rows: 1
   :widths: 31 69

   * - Keys
     - Input
   * - Arrow keys
     - Directional pad
   * - A / B / X / Y
     - Matching face buttons
   * - E / D / S / F
     - Left stick up, down, left and right
   * - I / K / J / L
     - Right stick up, down, left and right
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

Recording and replaying controls with JoystickLogFileItem
--------------------------------------------------------------------------------------------

#. Create one JoystickLogFileItem directly under the world or the simulator.
#. In the Property View, set Mode to Record and enter a new file name such as ``drive.yaml`` in a writable directory under Log file.
#. If using the Virtual Joystick dialog, open it now. Start the simulation, drive for a few seconds and stop. Look for the JoystickSeq child item and check the saved path in the Message View.
#. Switch Mode to Playback and select the saved file under Log file. Start the simulation from the initial pose. The axis and button inputs are replayed at their recorded times.

.. list-table:: JoystickLogFileItem properties
   :header-rows: 1
   :widths: 31 69

   * - Property
     - Description
   * - Mode
     - Select Record (default) or Playback.
   * - Log file
     - YAML file to write or read. Leave it blank (default) to record only to JoystickSeq. You can save the sequence later.
   * - Actual log file
     - Shows the path in use, including any time stamp.
   * - Input device
     - For recording, select Automatic (default), Virtual Joystick or a connected device. The first two use the dialog if it is open at the start of the run.
   * - Time-stamp suffix
     - Adds the recording start date and time to the file name. Off by default. Enable it for repeated runs.
   * - Recording frame rate
     - Samples per second, limited to the simulation step frequency. Zero (default) records every step.

.. seealso::

   :doc:`/plugins/ally-plugin`, :doc:`/plugins/joystick-action-plugin`
