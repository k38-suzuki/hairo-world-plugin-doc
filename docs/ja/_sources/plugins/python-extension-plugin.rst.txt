.. index:: PythonExtension, PythonでTankを操縦する

PythonExtensionプラグイン
================================================================================

.. contents:: 目次
   :local:
   :depth: 2

PythonExtensionプラグインの概要
------------------------------------------------------------------------------------------------

Pythonスクリプトから機体を制御します。Body、Python、WorldEditが必要です。次の設定でビルドします。

.. code-block:: text

   ENABLE_PYTHON=ON
   CHOREONOID_PYTHON_BINDING_BACKEND=nanobind
   BUILD_PYTHON_EXTENSION_PLUGIN=ON

PythonでTankを操縦する
------------------------------------------------------------------------------------------------

#. ゲームパッドを接続し、プラグイン集の ``sample/PythonController/project/PythonTank.cnoid`` を開きます。
#. Tankの下のPythonコントローラアイテムを選び、「スクリプト」で ``TankJoystickController.py`` を確認します。
#. AISTSimulatorを選んでシミュレーションを開始し、左スティックで走行、右スティックで砲塔を操作します。

.. figure:: images/PythonExtension.svg
   :align: center
   :alt: PythonTank.cnoid Tank → Controller initialize(io) → control() TankJoystickController.py

   PythonでTankを操縦する

Controllerクラスの制御処理
------------------------------------------------------------------------------------------------

.. list-table:: Controllerクラスの制御処理
   :header-rows: 1
   :widths: 32 68

   * - 項目
     - 説明
   * - ``initialize(self, io)``
     - 機体と関節を取得して入出力を指定します。成功時にTrueを返します。
   * - ``control(self)``
     - 制御周期ごとに目標値を更新します。継続時にTrueを返します。
