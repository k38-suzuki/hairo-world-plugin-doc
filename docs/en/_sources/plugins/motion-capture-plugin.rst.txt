.. index:: MotionCapture, Recording motion, paths and contact

MotionCapture Plugin
=======================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Save changes in robot pose for playback or record its path as a series of points for comparison.

Required plugins include Body.

Recording motion, paths and contact
--------------------------------------

This example uses **Tank.cnoid**. Record Tank and the path of its root link.

#. Expand Simulators and add a MotionCapture item under AISTSimulator. Select it.
#. Set Target bodies to Tank, Recording to full and enable Record motion. Enable Record trajectories for the path.
#. For automatic saving, specify an output directory. Drive for a few seconds and stop.
#. Expand the results in the tree. Compare Root under Trajectories with the motion sequence.

.. figure:: images/MotionCaptureItem.png
   :align: center
   :alt: Recording mode, destination and data selection

   Recording mode, destination and data selection

.. list-table:: Recording properties
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Target bodies
     - Separate names with commas. A blank field selects bodies with PassiveMarker devices.
   * - Marker detection
     - Tests which markers are visible to a virtual observer.
   * - Recording
     - Full retains the whole run. Tail keeps the most recent window. Off retains no sequence.
   * - Recording window
     - Seconds kept in tail mode. Default 300 s, minimum 0.000001 s.
   * - Auto save
     - Creates a timestamped directory and saves records when the simulation ends.
   * - Output directory
     - Defaults to MotionCapture when blank. Relative paths start at the project directory or the home directory for an unsaved project.
   * - Record detected markers only
     - With detection enabled, keeps only observed markers.
   * - Record motion
     - Saves body motion.
   * - Record trajectories
     - Saves root and marker positions as point clouds.
   * - Record contacts
     - Records contact states over time.
   * - Record joystick
     - Records stick and button inputs.
   * - Device
     - Input device to record. Default /dev/input/js0.
   * - Bone color
     - Color of lines connecting markers. Choose red, green, blue, yellow, white or gray.
   * - Topology type
     - Choose a chain for a single series or a tree for branches.

Choosing an output file
--------------------------

.. list-table:: Files produced by enabled recordings
   :header-rows: 1
   :widths: 31 69

   * - File
     - Contents
   * - MotionSeq.yaml
     - Motion sequence for reproducing poses.
   * - Root.pcd
     - Path of the root link origin.
   * - MarkerName.pcd
     - Path of an individual marker, named after the marker.
   * - DetectionSeq.yaml
     - Marker detection results at each time.
   * - ContactSeq.yaml
     - Contact state at each time.
   * - JoystickSeq.yaml
     - Input history when joystick recording is enabled.

Adding markers
-----------------

Attach a :ref:`PassiveMarker <device-passivemarker>` to the link you want to track. On the observing side, orient the :ref:`ScopeDevice <device-scopedevice>` and adjust its range so that the marker lies inside its field of view.

.. figure:: images/tail.svg
   :align: center
   :alt: Full recording and a four-second tail for a ten-second run

   Full recording and a four-second tail for a ten-second run

When markers are missing
---------------------------

Initially marker detection and motion, trajectory and contact recording are on. Auto save and joystick recording are off. ScopeDevice looks along its local positive X axis. Enable both devices and place the marker close to the observer within its field of view. Remove obstacles, then restore the original setup gradually to distinguish distance, view angle and occlusion.

Operating notes
------------------

If no target body is found, copy its exact name from the tree. For long runs, switch to tail mode and disable unwanted recordings to limit memory use.


.. seealso::

   :doc:`/plugins/motion-replay-plugin`, :doc:`/plugins/body-contact-plugin`, :doc:`/plugins/frechet-distance-plugin`
