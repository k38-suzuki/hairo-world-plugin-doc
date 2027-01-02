.. index:: ResourceMonitor, Monitoring processor load and memory

ResourceMonitor Plugin
=========================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Measure how additional cameras affect the simulation. You can pause automatically at a memory limit.

Required plugins include Body.

Monitoring processor load and memory
---------------------------------------

This example uses **Tank.cnoid**. Choose Tools - Resource Monitor to compare the idle and running states.

#. Note the initial usage. Start CSV recording and choose the destination.
#. Run the simulation and observe memory use and growth.
#. To test a limit, enter a value above the current usage in GiB and enable Pause simulation at limit.
#. Stop CSV recording. Change only the camera count and compare runs of equal duration.

.. figure:: images/monitor.png
   :align: center
   :alt: Idle display with dashes for unavailable GPU readings

   Idle display with dashes for unavailable GPU readings

Readings and settings in the Resource Monitor dialog
--------------------------------------------------------------------------------------------

.. list-table:: Readings and settings in the Resource Monitor dialog
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - CPU usage [%]
     - Processor load.
   * - Memory usage [MiB]
     - Memory used by the process.
   * - Memory growth [MiB/s]
     - Change per second. Check for sustained increases.
   * - GPU usage [%]
     - Percentage of time the GPU is busy.
   * - GPU memory usage [MiB]
     - Video memory in use, including other applications.
   * - Memory limit [GiB]
     - 0–4096. Zero disables the limit. One GiB equals 1024 MiB.
   * - Pause simulation at limit
     - Pauses a running simulation at or above the limit.
   * - Record CSV
     - Choose an output file when starting. Stop recording when finished.

Comparing CSV files
----------------------

.. list-table:: The nine columns
   :header-rows: 1
   :widths: 31 69

   * - Column
     - Meaning
   * - unix_ms
     - UNIX time of the sample in milliseconds.
   * - simulation_s
     - Elapsed simulation time in seconds.
   * - real_time_factor
     - Simulation speed relative to wall time. A value of 1 means real time.
   * - rss_mib
     - Physical memory used by Choreonoid in MiB.
   * - growth_mib_s
     - Memory growth in MiB/s.
   * - cpu_percent
     - CPU use as a percentage.
   * - fps
     - Frames rendered per second.
   * - gpu_percent
     - GPU use as a percentage or N/A if unavailable.
   * - vram_mib
     - Video memory usage in MiB or N/A if unavailable.

.. note::

   Measurement stops when the dialog is hidden. Keep it open while monitoring. Values update about once per second. After a pause at the limit, raise it or set it to zero before resuming.

.. seealso::

   :doc:`/plugins/motion-capture-plugin`, :doc:`/plugins/vfx-plugin`
