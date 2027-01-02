.. index:: AnalogMeter, 圧力計の針を動かす

AnalogMeterプラグイン
================================================================================

.. contents:: 目次
   :local:
   :depth: 2

AnalogMeterプラグインの概要
------------------------------------------------------------------------------------------------

圧力計の針を動かし、指示値と正常範囲を見比べます。Bodyプラグインが必要です。ビルド時に ``BUILD_ANALOG_METER_SAMPLE=ON`` を指定します（初期値はOFF）。

圧力計の針を動かす
------------------------------------------------------------------------------------------------

#. プラグイン集の ``sample/AnalogMeter/sample/AnalogMeterSweep.cnoid`` を開きます。
#. シミュレーションを開始し、正面から針を観察します。
#. 4秒で0から100 kPaに上がり、8秒で0に戻ることを確認します。

.. figure:: images/AnalogMeter.svg
   :align: center
   :alt: 0 s 0 kPa → 4 s 100 kPa → 8 s 0 kPa

   圧力計の針を動かす

PressureGauge.bodyのAnalogMeterの設定例
------------------------------------------------------------------------------------------------

.. list-table:: PressureGauge.bodyのAnalogMeterの設定例
   :header-rows: 1
   :widths: 32 68

   * - 項目
     - 説明
   * - 名前と表示
     - デバイス名は ``Pressure`` 、``on`` はtrue、``size`` は0.4 mです。
   * - 目盛
     - ``min_value`` は0、``max_value`` は100、``unit`` はkPaです。
   * - 正常範囲
     - ``normal_min`` は20、``normal_max`` は80です。
