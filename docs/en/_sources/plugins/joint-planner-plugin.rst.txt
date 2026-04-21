.. index:: JointPlanner, Planning a path for a robot arm

JointPlanner Plugin
======================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

JointPlanner searches for a motion between two poses that avoids obstacles.

Set ``BUILD_JOINT_PLANNER_PLUGIN=ON`` when building Choreonoid. Required plugins include Body, OMPL.

Planning a path for a robot arm
----------------------------------

Use the PA10 arm project below with OMPL. Add a JointMotionPlanItem under the robot. Right-click this item to access the planning commands.

.. code-block:: text

   sample/JointPlanner/PA10ObstacleAvoidance.cnoid

#. Move the joints to the initial pose and choose Teach start pose.
#. Set a different pose and choose Teach goal pose. Use the two Show commands to verify the poses.
#. For an intermediate pose, choose Waypoints - Add current pose.
#. Choose Plan joint motion. Check the result of each segment in the Message View.
#. Once all segments pass, select Preview checked motion. Stop the preview before editing.

.. figure:: images/JointPlanner-flow.svg
   :align: center
   :alt: Planning with intermediate poses

   Planning with intermediate poses

.. list-table:: Planning commands
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Show start pose
     - Displays the stored initial pose.
   * - Show goal pose
     - Displays the stored final pose.
   * - Waypoints
     - Select a numbered pose to display, replace with the current pose, move earlier or later, or remove.
   * - Plan joint motion
     - Checks for direct connections and searches for detours where collisions occur.
   * - Preview
     - Plays the checked motion in the scene without sending commands to hardware.

Operating notes
------------------

If a stored pose intersects an obstacle, correct it and teach it again. Replan after changing a pose or modifying the scene during planning.


.. seealso::

   :doc:`/plugins/world-edit-plugin`, :doc:`/plugins/body-contact-plugin`
