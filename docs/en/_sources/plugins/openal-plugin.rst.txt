.. index:: OpenAL, Hearing collisions and distance warnings

OpenAL Plugin
================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

OpenAL plays collision and rotor sounds, signals simulation events and converts distance to a sequence of beeps.

Set ``BUILD_OPEN_AL_PLUGIN=ON`` when building Choreonoid. Required plugins include Body, CFD.

Hearing collisions and distance warnings
-------------------------------------------

This example uses **Tank.cnoid**. Install OpenAL on a UNIX-like system. Use File - New to create the following items. Rotor sounds require a model with rotors.

#. Lower the volume. Create an AL Tone item and select manual playback and a single tone. Try play and stop from its context menu.
#. Add an AL Sound Simulator to AISTSimulator. Enable only collision sounds and try driving.
#. Add an AL Sensor Auralizer under Tank. Select Kinect as the target range camera. Add a GL Vision Simulator under AISTSimulator for depth images.
#. With the sensor running, vary the distance to an object and listen for changes in the interval.

.. figure:: images/OpenAL-flow.svg
   :align: center
   :alt: Testing tones, collisions and distance warnings

   Testing tones, collisions and distance warnings

.. list-table:: Sound and sensor settings
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Collision sound
     - Enables sound on impact. On by default.
   * - Rotor sound
     - Enables sound from spinning rotors. On by default.
   * - Master volume
     - Overall level, 0–100. Default 100.
   * - Collision volume
     - Collision level, 0–100. Default 100.
   * - Rotor volume
     - Rotor level, 0–100. Default 100.
   * - Target sensor
     - Name of the range sensor or range camera on the body.
   * - Minimum warning distance
     - Lower bound, initially 0.1 m.
   * - Maximum warning distance
     - Upper bound, initially 1.0 m. Set above the minimum.
   * - Base frequency
     - Pitch of the warning, initially 440 Hz.
   * - Maximum period
     - Longest interval, initially 0.5 s. The interval shortens as the object approaches.

Triggering a tone
--------------------

.. list-table:: AL Tone properties
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Playback trigger
     - Manual, simulation start, pause, resume, finish, a specified time or regular intervals.
   * - Playback start time
     - First playback time in seconds, zero or later.
   * - Playback interval
     - At least 0.001 s for periodic playback.
   * - Playback pattern
     - Single, double, triple or continuous. Available fields depend on the trigger.
   * - Frequency
     - Pitch in Hz. Default 440.
   * - Volume
     - Level from 0 to 100. Default 100.
   * - Duration
     - 0.001–60 s.
   * - Repeat count
     - 1–999 repetitions.
   * - Rest time
     - Wait between repetitions, 0–3600 s.

.. note::

   Tone frequency ranges from 0.01 to 22049.99 Hz. The minimum warning distance must be nonnegative and below the maximum. The maximum period must be positive. Continuous tones hide unused fields.

Operating notes
------------------

Check the OpenAL output and system volume. For missing warnings, check the target name, parent body and depth image updates.


.. seealso::

   :doc:`/plugins/cfd-plugin`
