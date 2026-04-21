.. index:: FrechetDistance, Measuring the separation between paths

FrechetDistance Plugin
=========================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

The discrete Fréchet distance compares two ordered paths even if the robot travels at different speeds.

Set ``BUILD_FRECHET_DISTANCE_SAMPLE=ON`` when building Choreonoid. Required plugins include Body.

Measuring the separation between paths
-----------------------------------------

This example uses **Tank.cnoid**. Record two runs with :doc:`/plugins/motion-capture-plugin` and obtain Root.pcd from each run. Enable FrechetDistance under View - Show Toolbar.

#. Open both ASCII PCD files as point cloud items in the same coordinate frame.
#. Select only the first item and click PCD1. Check the confirmation message.
#. Select only the second, click PCD2 and then Calc.
#. Read the distance in meters in the Message View. Selecting the same file twice gives 0 m.

.. figure:: images/FrechetDistance-flow.svg
   :align: center
   :alt: Comparing two sequences of points

   Comparing two sequences of points

.. list-table:: Inputs and calculation
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Point cloud file
     - The first three numbers per line after DATA ascii give X, Y and Z.
   * - PCD1
     - Registers the original file of the selected reference cloud.
   * - PCD2
     - Registers the comparison file. Moving an item in the scene leaves the saved coordinates unchanged.
   * - Calc
     - Runs once both paths have been set. Wait for completion before starting another calculation.

Interpreting the result
--------------------------

Two identical straight paths offset sideways by 0.2 m have a distance of 0.2 m. The result is distinct from an average error over time.

.. figure:: images/pcd.svg
   :align: center
   :alt: Equal spacing and point order with a lateral offset

   Equal spacing and point order with a lateral offset

Preparing test data
----------------------

Save the following as A.pcd. Make a copy named B.pcd and change the middle number in each of the last three lines to 0.2. Keep the point order unchanged.

.. code-block:: text

   VERSION .7
   FIELDS x y z
   SIZE 4 4 4
   TYPE F F F
   COUNT 1 1 1
   WIDTH 3
   HEIGHT 1
   VIEWPOINT 0 0 0 1 0 0 0
   POINTS 3
   DATA ascii
   0 0 0
   1 0 0
   2 0 0

Operating notes
------------------

Check for binary or empty files if reading fails. Reversing the travel direction can change the result even for the same shape.


.. seealso::

   :doc:`/plugins/motion-capture-plugin`
