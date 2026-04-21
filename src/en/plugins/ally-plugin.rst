.. index:: Ally, Using the built-in gamepad on a handheld PC

Ally Plugin
==============

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

On supported Linux handhelds, the built-in controls act as a standard gamepad.

Set ``BUILD_ALLY_PLUGIN=ON`` when building Choreonoid. Required plugins include JoystickAdapter.

Using the built-in gamepad on a handheld PC
----------------------------------------------

This example uses **Tank.cnoid**. Check the device before using the left stick to drive and the right stick to turn the turret.

#. Enable the built-in gamepad. Open Tools - Joystick Tester and select its device name.
#. Move the sticks one at a time and check which axes respond.
#. Test the triggers, directional pad, START and SELECT. Open the project and try the controls.

.. figure:: images/Ally-flow.svg
   :align: center
   :alt: Checking the input mapping

   Checking the input mapping

.. list-table:: Gamepad assignments
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Device name
     - Supported names are Asus Keyboard and ASUSTeK Computer Inc. N-KEY Device.
   * - Sticks
     - The left stick uses axes 0 and 1, the right stick 3 and 4, and the directional pad 6 and 7.
   * - Triggers
     - Left and right use axes 2 and 5.
   * - Button numbers
     - A, B, X and Y use 0 to 3. L and R use 4 and 5, SELECT and START 6 and 7, and stick clicks 8 and 9.
   * - Logo button
     - Unassigned on Asus Keyboard. Button 10 on the N-KEY Device.

Operating notes
------------------

Other device names may have different mappings. The restart and power-off desktop entries control the operating system. Leave them alone during input tests.


.. seealso::

   :doc:`/plugins/joystick-adapter-plugin`
