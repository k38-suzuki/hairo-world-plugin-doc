.. index:: MotionReplay, Replaying previous runs in the same scene

MotionReplay Plugin
======================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Overlay a previous run on the current scene to see where the paths diverge.

Required plugins include Body.

Replaying previous runs in the same scene
--------------------------------------------

This example uses **Tank.cnoid**. Use :doc:`/plugins/motion-capture-plugin` to record Tank from the same starting pose for each run.

#. Open the Scene View. Select a motion sequence under the body that includes the root link position and orientation.
#. Right-click the record and save it for replay as .seq or .yaml. Open Tools - Motion Replay after saving.
#. Check the row to show and move the time bar.
#. Save a second run. Adjust one offset in steps of 0.1 s until both robots arrive at the same point together.

.. figure:: images/replay.png
   :align: center
   :alt: A new row appears after saving a motion

   A new row appears after saving a motion

.. list-table:: Replay settings
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Motion record
     - Check a row to display the recorded movement.
   * - Time offset [s]
     - Added to the current time. Range −86400 to 86400. At time 3 s an offset of +1 selects the record at 4 s.
   * - Remove
     - Removes the entry from the list while retaining the file.
   * - Saving the project
     - Stores motion file references, visibility and offsets. Move the motion files with the project.

Operating notes
------------------

Check the sequence type and parent item. Joint angles alone cannot reproduce the root pose. Check references after moving files.


.. seealso::

   :doc:`/plugins/motion-capture-plugin`, :doc:`/plugins/body-contact-plugin`
