.. index:: IntervalTimer, Set the delay before starting

IntervalTimer Plugin
================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------------------------------------------

Start a simulation from its initial state after a countdown. Requires the Body plugin. Build with ``BUILD_INTERVAL_TIMER_SAMPLE=ON``. The default is OFF.

Set the delay before starting
------------------------------------------------------------------------------------------------

#. Open ``Tank.cnoid`` and select AISTSimulator.
#. Choose Options - Interval Timer - 3 Seconds.
#. Watch the Message View count down from 3 to 1 and check that you can drive Tank.

.. figure:: images/IntervalTimer.svg
   :align: center
   :alt: 3 → 2 → 1 Countdown → Start Run from initial state → After stopping Wait 2 s and repeat

   Set the delay before starting

Interval Timer menu settings
------------------------------------------------------------------------------------------------

.. list-table:: Interval Timer menu settings
   :header-rows: 1
   :widths: 32 68

   * - Item
     - Description
   * - Off (default)
     - Cancel a pending delay or countdown.
   * - 3, 5 or 10 Seconds
     - Selecting a delay immediately starts the countdown.
