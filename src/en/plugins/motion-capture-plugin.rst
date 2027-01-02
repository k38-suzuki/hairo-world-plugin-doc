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

Recording properties of the MotionCapture item
--------------------------------------------------------------------------------------------

.. list-table:: Recording properties of the MotionCapture item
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
   * - Bone width
     - Width of the lines connecting markers. The default is 2 and the minimum is 1.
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
     - Motion sequence that records changes in pose.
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

.. figure:: images/tail.svg
   :align: center
   :alt: Full recording and a four-second tail for a ten-second run

   Full recording and a four-second tail for a ten-second run

Marker and detector device settings in the body file
--------------------------------------------------------------------------------------------

Attach a :ref:`PassiveMarker <device-passivemarker>` to the link you want to track. On the observing side, orient the :ref:`ScopeDevice <device-scopedevice>` and adjust its range so that the marker lies inside its field of view. Add each node to the ``elements`` list of its link. See :ref:`device-common-fields` for the mounting position and orientation.

.. index:: PassiveMarker

.. _device-passivemarker:

PassiveMarker device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Places a marker at the point to track.

.. list-table:: PassiveMarker device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``PassiveMarker``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``radius``
     - Marker radius. Defaults to 0.05 m.
   * - ``color``
     - RGB colour. Defaults to red, ``[ 1, 0, 0 ]``.
   * - ``transparency``
     - Transparency from 0 (opaque, the default) to 1 (transparent).
   * - ``symbol``
     - Shows a symbol in the Scene View. Defaults to ``true``.

.. index:: ScopeDevice

.. _device-scopedevice:

ScopeDevice device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defines the viewing volume for marker detection. The device looks along its positive X axis.

.. list-table:: ScopeDevice device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``ScopeDevice``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``field_of_view``
     - Horizontal field of view in degrees, greater than 0 and less than 180. Defaults to 65.
   * - ``far_distance``
     - Depth along the viewing axis. Use a positive distance. Defaults to 10 m.
   * - ``aspect_ratio``
     - Width and height of the viewing area as a ratio of two positive numbers. Defaults to ``[ 16, 9 ]``.
   * - ``diffuse``
     - RGB diffuse colour of the viewing volume. Defaults to ``[ 1, 0, 0 ]``.
   * - ``ambient_intensity``
     - Ambient reflectance. Defaults to 0.
   * - ``shininess``
     - Surface shininess. Defaults to 0.
   * - ``transparency``
     - Transparency from 0 (opaque, the default) to 1 (transparent).

When markers are missing
---------------------------

Initially marker detection and motion, trajectory and contact recording are on. Auto save and joystick recording are off. ScopeDevice looks along its local positive X axis. Enable both devices and place the marker close to the observer within its field of view. Remove obstacles, then restore the original setup gradually to distinguish distance, view angle and occlusion.

.. seealso::

   :doc:`/plugins/motion-log-plugin`
