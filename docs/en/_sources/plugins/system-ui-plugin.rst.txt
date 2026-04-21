.. index:: SystemUI, Enlarging the scene and saving the layout

SystemUI Plugin
==================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Display a larger scene during a presentation or return to the layout captured at startup.

Enlarging the scene and saving the layout
--------------------------------------------

This example uses **Tank.cnoid**. Arrange the Scene View around Tank and save the view layout.

#. Open the Scene View and adjust the viewpoint.
#. Choose View - Immersive Mode. The window fills the screen and hides menus, toolbars, view tabs and the status bar.
#. Right-click the scene and select Exit Immersive Mode.
#. Arrange the views and choose File - Save Layout. Select a destination and confirm before overwriting an existing file.

.. figure:: images/SystemUI-flow.svg
   :align: center
   :alt: Entering and leaving immersive mode

   Entering and leaving immersive mode

.. list-table:: Display commands
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Immersive Mode
     - Present the scene full screen. The startup option is ``--immersive``.
   * - Save Layout
     - Writes view states and positions to a .cnoid file. Use a different name from the project. Save robots and environments in the project.
   * - View - Layout - Restore Startup Layout
     - Restores the views and scene state retained at startup.

Operating notes
------------------

Open the Scene View if immersive mode is unavailable. Restoring the layout leaves model and pose edits intact.


.. seealso::

   :doc:`/plugins/world-edit-plugin`, :doc:`/plugins/tpv-camera-plugin`
