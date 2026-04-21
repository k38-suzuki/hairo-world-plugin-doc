ステップ2　コントローラの実装
=================================

.. contents:: 目次
   :local:
   :depth: 2

コントローラの形式
---------------------

機体が床に落ちないよう、重力とつり合う推力を与えてみましょう。ここではC++のSimpleControllerを使います。Choreonoidが共有ライブラリを読み込み、計算の各ステップで制御処理を呼び出します。

DroneController1の実装
-----------------------------------------

.. literalinclude:: src/drone/DroneController1.cpp
   :language: cpp

プロジェクトディレクトリの作成
---------------------------------

Choreonoidのソースの ``ext`` 以下に ``drone`` を作り、上の内容を ``DroneController1.cpp`` として保存します。別の場所を使うときはCMakeの ``ADDITIONAL_EXT_DIRECTORIES`` にそのパスを指定します。

コントローラのビルド
-----------------------

本体をビルドする際にこのディレクトリも処理するようにします。

CMakeLists.txtの記述
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

同じディレクトリに ``CMakeLists.txt`` を作ります。1行目でモジュール名とソースファイルを指定し、2行目でRotorを提供するCFDプラグインをリンクします。

.. literalinclude:: src/drone/CMakeLists.txt
   :language: cmake
   :lines: 1-2

コンパイル
~~~~~~~~~~~~~~~~~~

Choreonoidのソースディレクトリから、ビルド先が ``build`` の場合は次のように実行します。

.. code-block:: bash

   cd build
   cmake ..
   make

ソースと同じ場所でビルドする場合はそこで ``cmake .`` 、``make`` を実行します。``lib/choreonoid-x.x/simplecontroller`` に ``DroneTutorial_DroneController1.so`` ができたことを確認します。

コントローラアイテムの作成
-----------------------------

ステップ1のプロジェクトでDroneを選び、「ファイル」－「新規」からシンプルコントローラを生成します。親のボディが制御対象になります。

.. figure:: images/step2-1.png
   :width: 320px
   :align: center
   :alt: Droneの子に置いたコントローラ

   Droneの子に置いたコントローラ

コントローラ本体の設定
-------------------------

プロパティの「コントローラモジュール」のファイル選択ボタンを押し、先ほどの共有ライブラリを選択します。プロジェクトを ``step2.cnoid`` として保存します。

.. figure:: images/step2-2.png
   :width: 320px
   :align: center
   :alt: モジュールを指定する欄

   モジュールを指定する欄

シミュレーションの実行
-------------------------

初期状態から開始し、ステップ1と比べてください。水平な姿勢では4つのロータの推力の合計が重力とつり合い、初期の高さにとどまります。

プログラムの解説
-------------------

SimpleControllerクラス
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

SimpleControllerを継承し、開始時に呼ばれる ``initialize`` と周期ごとに呼ばれる ``control`` を定義します。

ヘッダの読み込み
~~~~~~~~~~~~~~~~~~~

``cnoid/Rotor`` がロータの操作を、``cnoid/SimpleController`` が制御の基本機能を提供します。

メンバ変数
~~~~~~~~~~~~~~~~~~

``ioBody`` に機体を、``rotor`` の4要素に各ロータを保持します。

initialize関数
~~~~~~~~~~~~~~~~~~~~~~~~~~~

``findDevice`` にモデルと同じ名前を渡し、右前から順に取得します。各デバイスの入力を ``enableInput`` で有効にします。

control関数
~~~~~~~~~~~~~~~~~~~~~

機体の総質量に9.80665を掛け、4で割った値を各ロータの推力にします。トルクの符号は交互に変え、``notifyStateChange()`` で変更を通知します。

ファクトリ関数
~~~~~~~~~~~~~~~~~~

末尾の ``CNOID_IMPLEMENT_SIMPLE_CONTROLLER_FACTORY`` にクラス名を渡すと、モジュールの読み込み時にこのクラスのインスタンスが生成されます。
