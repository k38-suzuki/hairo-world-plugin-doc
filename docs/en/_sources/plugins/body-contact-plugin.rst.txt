.. index:: BodyContact, Counting contacts and examining individual links

BodyContact Plugin
=====================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Two records answer different questions. A collision sequence shows how often two bodies touch. A contact point log shows when each link makes or loses contact.

Required plugins include Body.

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
------------------

Finish recording before extracting a nonempty log. Displaying contact points alone does not create a log. Record again with the same model if frames are missing or the link structure changed.


.. seealso::

   :doc:`/plugins/motion-capture-plugin`, :doc:`/plugins/motion-replay-plugin`
