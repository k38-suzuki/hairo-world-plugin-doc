.. index:: GNSS, Check Tank position and velocity

GNSS Plugin
================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------------------------------------------

Simulate satellite positioning as a vehicle moves. Requires the Body plugin. Build with ``BUILD_GNSS_SAMPLE=ON``. The default is OFF.

Check Tank position and velocity
------------------------------------------------------------------------------------------------

#. Open ``sample/GNSS/project/GNSSTank.cnoid`` in the plugin collection.
#. Start the simulation. Tank drives forward, turns and moves forward again automatically.
#. Check the Message View for latitude, longitude, altitude and east, north and up velocities.

.. figure:: images/GNSS.svg
   :align: center
   :alt: 1–4 s Forward → 4–6 s Turn → 6–9 s Forward

   Check Tank position and velocity

GNSSSimulatorItem defaults
------------------------------------------------------------------------------------------------

.. list-table:: GNSSSimulatorItem defaults
   :header-rows: 1
   :widths: 32 68

   * - Item
     - Description
   * - Origin latitude, longitude and altitude
     - The world origin is 37° N, 141° E at 0 m.
   * - North angle
     - At 0°, X points east and Y points north.
   * - Fix mode and satellites
     - Standalone with 12 satellites. No fix omits position and velocity from the output.
   * - Position noise
     - Off. When enabled, Standalone, RTK float and RTK fixed scale the standard deviations by 1, 0.1 and 0.01 respectively.
