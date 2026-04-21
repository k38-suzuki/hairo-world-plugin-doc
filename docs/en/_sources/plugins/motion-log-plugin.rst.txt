.. index:: MotionLog, Contact counts, Replaying previous runs in the same scene

MotionLog Plugin
======================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Overlay a previous run on the current scene to see where the paths diverge.

Two records answer different questions. A collision sequence shows how often two bodies touch. A contact point log shows when each link makes or loses contact.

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

Counting contacts and examining individual links
---------------------------------------------------

This example uses **Tank.cnoid**. The floor belongs to Labo1. The tracks on Tank are TRACK_L and TRACK_R.

#. Enable collision detection on World and collision data recording on AISTSimulator. For individual links, select Tank and add a Body Contact Point Logger from File - New.
#. Run briefly, stop and expand the recorded items in the item tree.
#. Right-click CollisionSeqItem and choose Count body contacts. Read each body pair and its count in the Message View.
#. Right-click BodyContactPointLogItem, choose Extract contact states and open ContactState.

.. figure:: images/BodyContact-flow.svg
   :align: center
   :alt: Two contact episodes in six frames

   Two contact episodes in six frames

.. list-table:: Contact records
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Count body contacts
     - Consecutive frames of contact count once. The count increases after separation and renewed contact. Contacts between links of the same body are excluded.
   * - Extract contact states
     - Produces one column per link with 1 for contact and 0 for no contact.
   * - ContactState
     - A temporary sequence with the start time and frame rate of the log. Save it if needed.

Operating notes
----------------------------

Check the sequence type and parent item. Replay requires the root pose in addition to any joint angles. Check references after moving files.

Finish recording before extracting a nonempty log. Displaying contact points alone does not create a log. Record again with the same model if frames are missing or the link structure changed.

.. seealso::

   :doc:`/plugins/motion-capture-plugin`
