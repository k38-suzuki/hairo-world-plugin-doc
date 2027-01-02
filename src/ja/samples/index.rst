サンプル
==================================================

ここでは、``sample`` ディレクトリに収められているサンプルを紹介します。利用するサンプルの解説に記載されたCMakeの項目を有効にしてビルドしてください。

.. toctree::
   :maxdepth: 2

   /plugins/analog-meter-plugin
   /plugins/gnss-plugin
   /plugins/interval-timer-plugin
   /plugins/device-tuner-plugin
   /plugins/aero-effects-plugin
   /plugins/lift-sample-plugin
   /plugins/unsteady-flow-plugin
   /plugins/joint-planner-plugin
   /plugins/frechet-distance-plugin
   /plugins/radio-sample-plugin
   /plugins/phits-plugin
   /plugins/ally-plugin
   /plugins/openxr-plugin
   /plugins/icon-preview-plugin
   /plugins/s3-client-plugin
   /plugins/s3-sample1-plugin

機体と環境のサンプル
------------------------------------------------------------

:doc:`/install/index` の「実習とサンプルのビルド設定」を確認し、使用する機体の設定を有効にしてビルドします。以下のパスはプラグイン集の ``sample/`` からの相対パスです。ゲームパッドを接続し、プロジェクトを開いてシミュレーションを開始します。

* **Boston Dynamics**　``BostonDynamics/sample/`` の ``Spot.cnoid`` または ``SpotArm.cnoid`` を開きます。歩行モードでは左スティックで移動し、右スティックの左右で旋回します。
* **Kinova Robotics**　``KinovaRobotics/sample/`` の ``Gen2.cnoid`` 、``Gen3.cnoid`` 、``Gen3lite.cnoid`` から選びます。左右のスティックと方向キーで手先の位置と向きを変え、A、Bボタンでグリッパを開閉します。
* **DJI**　``DJI/sample/SimpleTello.cnoid`` では ``TelloJoystickController`` を使用します。
* **CFD**　``CFD/sample/BoxROV.cnoid`` は水中、``CFD/sample/HobbyDrone.cnoid`` は空中での操縦例です。HobbyDroneのカメラには :doc:`/plugins/vfx-plugin` が必要です。

機体モデルは ``ClearpathRobotics/model/`` 、階段や試験用プールなどの環境モデルは ``NARREC/model/`` から読み込めます。
