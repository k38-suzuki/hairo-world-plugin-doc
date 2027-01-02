.. index:: AnalogMeter, Run the pressure gauge

AnalogMeter Plugin
================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------------------------------------------

Watch a pressure gauge and compare the reading with its normal range. Requires the Body plugin. Build with ``BUILD_ANALOG_METER_SAMPLE=ON``. The default is OFF.

Run the pressure gauge
------------------------------------------------------------------------------------------------

#. Open ``sample/AnalogMeter/sample/AnalogMeterSweep.cnoid`` in the plugin collection.
#. Start the simulation and look at the dial from the front.
#. Check that the needle rises from 0 to 100 kPa in four seconds and returns to 0 after eight seconds.

.. figure:: images/AnalogMeter.svg
   :align: center
   :alt: 0 s 0 kPa → 4 s 100 kPa → 8 s 0 kPa

   Run the pressure gauge

AnalogMeter settings in PressureGauge.body
------------------------------------------------------------------------------------------------

.. list-table:: AnalogMeter settings in PressureGauge.body
   :header-rows: 1
   :widths: 32 68

   * - Item
     - Description
   * - Name and display
     - The device name is ``Pressure``, ``on`` is true and ``size`` is 0.4 m.
   * - Scale
     - Set ``min_value`` to 0, ``max_value`` to 100 and ``unit`` to kPa.
   * - Normal range
     - The sample uses 20 for ``normal_min`` and 80 for ``normal_max``.
