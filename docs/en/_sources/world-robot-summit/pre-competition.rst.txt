World Robot Summit 2025 Pre-Competition
============================================================

.. contents:: Contents
   :local:
   :depth: 2

The `WRS-Pre-2024 <https://github.com/wrs-frei-simulation/WRS-Pre-2024>`__ package is required for the 2024 event. The procedure below loads the course and positions the robots automatically.

Opening a competition course
-----------------------------------------------------------

Choose the command for your installation to start Choreonoid.

**With ROS 2**

.. code-block:: text

   ros2 run choreonoid_ros choreonoid ~/ros2_ws/src/choreonoid/ext/WRS2024PRE/registration/registration.yaml --wrs-util <mission_name>

**Standalone** (run from ``choreonoid/build``)

.. code-block:: text

   ./bin/choreonoid ../ext/WRS2024PRE/registration/registration.yaml --wrs-util <mission_name>

.. list-table:: Values for ``<mission_name>``
   :header-rows: 1
   :widths: 32 68

   * - Argument
     - Course and robots
   * - M1-1
     - M1, area 1 only. The AGX version of AizuSpider subscribes to ``/joy`` in ROS 2.
   * - M1-2
     - M1, area 2 only. The AGX version of AizuSpider subscribes to ``/joy`` in ROS 2.
   * - M2
     - All four M2 areas, without robots.
   * - M2-A1 through M2-A4
     - Only the indicated M2 area, without robots.

Using your own robot on the course
-----------------------------------------------------------------------

To include a robot of your own, proceed in four steps.

#. Copy the model files.
#. Prepare a project for the robot.
#. Prepare the YAML configuration.
#. Start Choreonoid.

Copying the model files
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Make a subdirectory such as ``model_<team_name>`` in ``choreonoid/ext/WRS2024PRE/model`` and copy all the model files there.
#. Build Choreonoid again. If the ROS 2 build overlooks the new files, repeat it with ``--cmake-clean-cache``.
#. Locate ``WRS2024PRE/model`` under ``install`` for ROS 2 or ``build/share`` for a standalone build. Check that it contains the new directory.

Preparing a robot project
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Start Choreonoid. Load the copy of the model in the resulting ``share`` directory. Avoid opening the source copy.
#. Set up the Simple Controllers and any other items the robot needs.
#. To publish camera images, range measurements or other sensor data over ROS 2, give the robot a **BodyROS2** child item.
#. Create a directory such as ``project_<team_name>`` under ``ext/WRS2024PRE/project`` and save the project (``.cnoid``) there.
#. Rebuild Choreonoid to put the project under ``install`` or ``build/share``.

Editing the YAML configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Duplicate ``registration_test.yaml`` under a name such as ``registration_<team_name>.yaml``. On line 2, enter the directory and project names. Omit the file extension.

.. code-block:: text

   robot_list: &RobotList [ <Directory_Name>/<Project_Name_Without_Extension> ]

For ``project_team1/my_robot.cnoid``, the entry is

.. code-block:: yaml

   robot_list: &RobotList [ project_team1/my_robot ]

.. list-table:: Main YAML entries
   :header-rows: 1
   :widths: 32 68

   * - Entry
     - Purpose
   * - ``name``
     - Use this identifier in place of ``<mission_name>``.
   * - ``robot_project``
     - Projects load in list order. Robot one starts on the left and robot two on the right.
   * - ``start_position``
     - Starting coordinates ``[x, y, z]`` in metres.
   * - ``enable_ros``
     - Set to ``true`` to add Joy subscribers automatically. Robot one receives ``/joy`` and robot two receives ``/joy2``.

Starting Choreonoid
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   ros2 run choreonoid_ros choreonoid <path/to/yaml> --wrs-util <mission_name>

.. note::

   Keep the arguments in the order shown. Correct any offset in the robot position with ``start_position`` in the YAML file.

Opening the qualifier and final courses
---------------------------------------------------------------------------------

**Qualifying round (4 October 2024)**

.. code-block:: text

   ros2 run choreonoid_ros choreonoid ~/ros2_ws/src/choreonoid/ext/WRS2024PRE/registration/registration_20241004.yaml

**Final round (5 October 2024)**

.. code-block:: text

   ros2 run choreonoid_ros choreonoid ~/ros2_ws/src/choreonoid/ext/WRS2024PRE/registration/registration_20241005.yaml

After startup, select the area on the WRSUtil bar and click **Build the selected mission**. The 2024 pre-competition version called this button **Open Project**.
