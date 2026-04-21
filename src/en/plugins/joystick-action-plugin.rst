.. index:: JoystickAction, Button presses and delayed input

JoystickAction Plugin
========================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

A controller can respond immediately to a button press or wait for a sustained press. JoystickAction supplies these behaviors to controllers that use it.

Button presses and delayed input
-----------------------------------

Consult the robot controls and open Joystick Tester. This plugin has no separate menu.

#. Press and hold a button. Check that the tester shows continuous input until release.
#. Repeat with a supported controller and compare short and long presses.
#. For a controller with delayed input, observe what happens after release.

.. figure:: images/JoystickAction-flow.svg
   :align: center
   :alt: How the controller interprets an input

   How the controller interprets an input

.. list-table:: Input actions
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - PushAction
     - Triggers once when the button changes from released to pressed.
   * - HoldAction
     - Triggers after the specified hold time. It can suppress further triggers until release.
   * - MultiPositionAction
     - Advances one position per press and wraps back to the first.
   * - DelayedJoystick
     - Keeps current and delayed inputs separate. Divide the delay by the simulation step and discard the fractional part. A 0.1 s delay at 0.01 s per step gives 10 frames.

.. figure:: images/press.svg
   :align: center
   :alt: From top to bottom, held input, press events and a successful long press

   From top to bottom, held input, press events and a successful long press

Operating notes
------------------

Check the controller instructions for supported actions. Installing the plugin alone leaves existing button assignments unchanged.


.. seealso::

   :doc:`/plugins/joystick-adapter-plugin`
