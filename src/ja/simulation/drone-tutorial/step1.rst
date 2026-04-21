ステップ1　シミュレーションプロジェクトの作成
=================================================

.. contents:: 目次
   :local:
   :depth: 2

Choreonoidの起動
-----------------------------

Choreonoidのビルド先で次のコマンドを実行します。ソースと同じ場所にビルドした場合はソースディレクトリで実行してください。

.. code-block:: bash

   bin/choreonoid

「ファイル」－「新規」－「ワールド」を選び、「生成」を押します。このWorldの下にシミュレーションに参加するモデルを置きます。

.. figure:: images/step1-1.png
   :width: 320px
   :align: center
   :alt: ワールドの作成

   ワールドの作成

Droneモデルの読み込み
-----------------------------

Worldを選択し、「ファイル」－「読み込み」からボディとして ``drone.body`` を開きます。DroneがWorldの直下にあることを確認します。位置が違う場合はドラッグして移動します。

.. figure:: images/step1-2.png
   :width: 320px
   :align: center
   :alt: Worldに追加したDrone

   Worldに追加したDrone

Droneにチェックを入れ、シーンビューで視点を変えて機体を確認します。

.. figure:: images/step1-3.png
   :width: 320px
   :align: center
   :alt: シーンビューに表示した機体

   シーンビューに表示した機体

床モデルの読み込み
---------------------

もう一度Worldを選び、Choreonoidの ``share/model/misc/floor.body`` を同じ方法で読み込みます。

.. figure:: images/step1-4.png
   :width: 320px
   :align: center
   :alt: DroneとFloorの配置

   DroneとFloorの配置

Floorをチェックすると高さ0の青い床が見えます。床を非表示にしてもWorldの下にあれば衝突の計算に使われます。

.. figure:: images/step1-5.png
   :width: 320px
   :align: center
   :alt: 床を表示した状態

   床を表示した状態

シミュレータアイテムの作成
-----------------------------

Worldを選び、「ファイル」－「新規」からAISTシミュレータを生成します。Drone、Floor、AISTSimulatorが同じ階層に並びます。

.. figure:: images/step1-6.png
   :width: 320px
   :align: center
   :alt: AISTシミュレータの配置

   AISTシミュレータの配置

プロパティの設定
-------------------

Droneを選び、プロパティビューで「自己干渉検出」の値をダブルクリックしてtrueにします。機体のリンク同士の衝突を調べる設定です。

.. figure:: images/step1-7.png
   :width: 320px
   :align: center
   :alt: Droneのプロパティ

   Droneのプロパティ

マルチコライダアイテムの作成
-------------------------------

Worldを選択し、「ファイル」－「新規」－「マルチコライダ」で種類をCFDにします。空気や水のある範囲をこのアイテムで指定します。チェックを外した領域は計算から除外されます。

.. figure:: images/step1-7-2.png
   :width: 320px
   :align: center
   :alt: CFD用のマルチコライダ

   CFD用のマルチコライダ

.. note::

   複数の領域が重なる部分では、アイテムツリーの下にある方の設定が優先されます。

マルチコライダのプロパティ
-----------------------------

.. list-table:: マルチコライダの設定項目
   :header-rows: 1
   :widths: 32 27 41

   * - 項目
     - 初期値
     - 内容
   * - 密度
     - 0.0
     - 流体の密度（kg/m³）
   * - 粘度
     - 0.0
     - 流体の粘度（Pa·s）
   * - 定常流
     - 0, 0, 0
     - 領域内で加える力の各成分（N）
   * - 形状
     - Box
     - 直方体、円柱、球から選択
   * - サイズ
     - 1, 1, 1
     - 直方体の各辺の長さ（m）
   * - 半径
     - 1.0
     - 円柱または球の半径（m）
   * - 高さ
     - 1.0
     - 円柱の高さ（m）
   * - 位置
     - 0, 0, 0
     - 中心のXYZ座標（m）
   * - RPY
     - 0, 0, 0
     - ロール、ピッチ、ヨーの順の角度（度）
   * - 拡散反射色
     - 0, 0, 0
     - 赤、緑、青の成分
   * - 透明度
     - 0
     - 領域の表示の透明度

ここでは直方体を選び、サイズを ``100 100 100`` に変更します。

.. figure:: images/step1-7-3.png
   :width: 320px
   :align: center
   :alt: 領域のサイズの変更

   領域のサイズの変更

サブシミュレータの作成
-------------------------

AISTSimulatorを選び、「ファイル」－「新規」からCFDシミュレータを追加します。機体に作用する流体の力やロータの推力を計算します。

.. figure:: images/step1-7-4.png
   :width: 320px
   :align: center
   :alt: CFDSimulatorの位置

   CFDSimulatorの位置

プロジェクトの保存
---------------------

「ファイル」－「名前を付けてプロジェクトを保存」で ``step1.cnoid`` として保存します。以後、変更した設定は保存ボタンで上書きできます。

.. figure:: images/step1-8.png
   :width: 320px
   :align: center
   :alt: プロジェクトの保存ボタン

   プロジェクトの保存ボタン

シミュレーションの開始
-------------------------

シミュレーションバーの開始ボタンを押します。まだ推力を与えていないので、Droneは落下し、床に接触して止まります。

.. figure:: images/step1-9.png
   :width: 320px
   :align: center
   :alt: シミュレーション開始ボタン

   シミュレーション開始ボタン

シミュレーションの停止
-------------------------

停止ボタンを押してから次のステップへ進んでください。

.. figure:: images/step1-11.png
   :width: 320px
   :align: center
   :alt: シミュレーション停止ボタン

   シミュレーション停止ボタン
