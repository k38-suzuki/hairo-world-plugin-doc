.. index:: WRSSessionExtension, Save marker assignments

WRSSessionExtension Plugin
================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------------------------------------------

Include a marker list in the session records. :doc:`wrs-session-plugin` and :doc:`visual-marker-plugin` are required. Enable both options.

.. code-block:: text

   BUILD_VISUAL_MARKER_PLUGIN=ON
   BUILD_WRS_SESSION_EXTENSION_PLUGIN=ON

Save marker assignments
------------------------------------------------------------------------------------------------

#. Open a world containing markers and select Simulation time in Session.
#. In Settings, choose a directory and file base name. Enable Auto Save and Marker list.
#. Start the session and check for a file ending in ``-markers.csv`` in the chosen directory.

.. figure:: images/WRSSessionExtension.svg
   :align: center
   :alt: Session Simulation time → Auto Save Select Marker list → Output -markers.csv

   Save marker assignments

Marker list output conditions
------------------------------------------------------------------------------------------------

.. list-table:: Marker list output conditions
   :header-rows: 1
   :widths: 32 68

   * - Item
     - Description
   * - Simulation time
     - Marker list is available as an automatic save target.
   * - Real time
     - Marker list is unavailable.
