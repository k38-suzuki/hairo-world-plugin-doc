.. index:: TaskEdit, Setting checkpoints and scores

TaskEdit Plugin
==================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Mark points on a course and record when the robot reaches them. Assign 10 points to the first gate and 20 to the goal.

Required plugins include Body, SimpleCollider.

Setting checkpoints and scores
---------------------------------

This example uses **Tank.cnoid**. Select Checkpoint when creating MultiCollider items under World. Add a PointSimulator item under AISTSimulator.

#. Create Gate and Goal at ``-2 -0.5 0.106`` and ``0 -0.5 0.106`` respectively. Set both sizes to ``1 1 1``.
#. Open the Checkpoint view. Check the names and scores. Set the simulator target body to Tank and the target link to CHASSIS.
#. Place Gate above Goal in the tree and enable scoring in tree order.
#. Start the simulation and pass Gate and Goal in order. Check the status, pass times and total of 30 points.

.. figure:: images/CheckpointEditView.png
   :align: center
   :alt: Checkpoint view before adding regions

   Checkpoint view before adding regions

.. figure:: images/PointSimulatorItem.png
   :align: center
   :alt: Target and time limit properties

   Target and time limit properties

.. list-table:: Checkpoint properties and columns
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Score
     - Nonnegative points per region. Stop the simulation before editing.
   * - Target body
     - Choose a named body or all movable bodies. Give duplicate bodies distinct names.
   * - Target link
     - Defaults to the root link. Select a tip link to test its origin instead.
   * - Score in item tree order
     - Requires checkpoints in order. Clear for a free route.
   * - Time limit
     - Seconds. Zero means unlimited. Scoring and simulation can end at different times.
   * - Selected checkpoints only
     - Restricts the entries shown for editing.
   * - Name
     - Name of the checkpoint item.
   * - Status
     - Whether the target link has reached the checkpoint.
   * - Pass time
     - Simulation time of arrival in seconds.

Using an existing pose
-------------------------

Stop the simulation. Select a body in the same world and choose Save Body Position from the checkpoint context menu. This copies the root position and attitude to the checkpoint. Restore Body Position moves the body in the opposite operation.

Displaying a large score and clock
-------------------------------------

Open LCD Score and LCD Time from the view list. In LCD Time, choose Time for elapsed time or Timer for the maximum time on the time bar minus the current time. Options - Interval Timer provides 3, 5 or 10 seconds of countdown before starting. It restarts after stopping, so disable it for a single run.

.. figure:: images/gates.svg
   :align: center
   :alt: Top view of the route. The circle marks the link origin.

   Top view of the route. The circle marks the link origin.

.. list-table:: Scoring rules
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Initial score
     - One point per checkpoint. The view accepts 0–1000000000.
   * - Repeated entry
     - A checkpoint scores only once per run.
   * - Exact time limit
     - Arrival at the limit still counts. Later arrivals are ignored while the simulation continues.

Operating notes
------------------

Touching a box with the chassis counts only if the link origin enters. Check order, link and time limit in turn.

.. figure:: images/LCDTimeView.png
   :align: center
   :alt: Initial LCD Time display

   Initial LCD Time display


.. seealso::

   :doc:`/plugins/simple-collider-plugin`, :doc:`/plugins/world-edit-plugin`, :doc:`/plugins/wrs-util-plugin`
