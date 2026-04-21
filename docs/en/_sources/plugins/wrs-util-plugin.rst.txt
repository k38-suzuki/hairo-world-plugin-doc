.. index:: WRSUtil, Recording a world log

WRSUtil Plugin
=================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Combine arena, robot and simulator projects to repeat experiments and replay their results.

Required plugins include Body.

Recording a world log
------------------------

This example uses **Tank.cnoid**. Under Options - World Log File, enable Auto Save. Select AISTSimulator and drive Tank. Stop to open the save dialog.

Assembling a mission
-----------------------

Show the WRSUtil bar from View - Show Toolbar.

#. Save your work and select a YAML file with Load a mission file. This example also requires the WRS2018 project files.
#. Select T1 under Select a mission and click Build the selected mission.
#. Check that World contains the arena, robot and simulator. After editing the mission file, update and build again.
#. Enable Auto Save, run briefly and check the save dialog after stopping.

.. figure:: images/WRSUtil-flow.svg
   :align: center
   :alt: From a mission file to a replayable log

   From a mission file to a replayable log

.. list-table:: Toolbar and logging options
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Load a mission file
     - Select the mission definition.
   * - Update missions
     - Reload an edited file.
   * - Build the selected mission
     - Load the projects for the selected mission.
   * - Auto Save
     - Finds a world log or creates a recording item at 50 frames per second. Opens the save dialog at the end.
   * - Time Stamp
     - Adds the time to the log name to distinguish runs.
   * - Start Live Playback
     - Follows a log while it is being written. The startup option is ``--start-live``.
   * - Save World Log File
     - Select a log with the save button and create an archive for replay.

Structure of wrs2018.yaml
----------------------------

.. code-block:: yaml

   format: WRSUtil
   format_version: 3.0
   share_subdirectory: WRS2018
   material_table: default
   robot_list: &RobotList [ AizuSpiderSS ]

   missions:
     -
       name: T1
       task_project: [ T1L ]
       robot_project: *RobotList
       robot_alignment: X+
       robot_spacing: 1.5
       start_position: [ 0.0, 0.0, 0.0 ]
       simulator_project: [ AISTSimulator ]
       view_project: SingleSceneView

.. list-table:: Mission file entries
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - format
     - Set to WRSUtil.
   * - format_version
     - Format version. A registered version takes priority when selecting the corresponding directory.
   * - share_subdirectory
     - Path relative to the share directory.
   * - material_table
     - Contact material table. Use default for the standard Choreonoid table.
   * - missions
     - List of missions.
   * - name
     - Unique name shown in the mission selector.
   * - task_project
     - Arena project. For all project entries use the file name under project without the .cnoid extension.
   * - robot_project
     - Project that loads the robot.
   * - simulator_project
     - Project that configures the simulator.
   * - view_project
     - Project that sets the view layout.
   * - start_position
     - Translation added to each original robot position.
   * - robot_alignment
     - Heading and direction in which to place the robots.
   * - robot_spacing
     - Separation between neighbors. In the X+ example each subsequent robot is 1.5 m farther in the negative Y direction.
   * - enable_recording
     - Enables recording. Off if omitted.
   * - enable_tracking
     - Enables tracking. Off if omitted.
   * - enable_ros
     - Enables ROS integration. Off if omitted.

.. list-table:: Placing multiple robots
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - X+ / X-
     - Face positive or negative X. Offset successive robots toward negative or positive Y respectively.
   * - Y+ / Y-
     - Face positive or negative Y. Offset successive robots toward positive or negative X respectively.
   * - ZX+ / ZX- / ZY+ / ZY-
     - The part after Z determines heading. Each subsequent robot is placed higher.
   * - robot_spacing
     - Specify a positive distance. Default 1.5 m.

Operating notes
------------------

Check duplicate names, project locations and the robot's SimpleController. The supplied YAML references competition projects that must be installed separately.

Selecting a mission at startup
---------------------------------

Set format to WRSUtil when passing a mission file as a startup argument. Specify the registered mission name after ``--wrs-util``.


.. seealso::

   :doc:`/plugins/task-edit-plugin`, :doc:`/plugins/motion-replay-plugin`

For examples of loading competition courses, see :doc:`/world-robot-summit/pre-competition` and :doc:`/world-robot-summit/wrs-2025`.
