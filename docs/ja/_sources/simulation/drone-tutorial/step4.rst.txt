ステップ4　カメラ画像のシミュレーションと取得
=================================================

.. contents:: 目次
   :local:
   :depth: 2

ステップ3のプロジェクトを ``step4.cnoid`` という名前で保存しておきます。

カメラデバイス
------------------

ステップ0で機首に取り付けたCameraから見える景色を確認します。次に、コントローラで画像を取得してファイルに保存します。

シーンビューのカメラの切り替え
---------------------------------

シーンバーのカメラ選択欄を開きます。システムの透視投影と平行投影に加え、表示中のモデルに取り付けたカメラが並びます。

.. figure:: images/step4-1.png
   :width: 320px
   :align: center
   :alt: カメラ選択欄

   カメラ選択欄

「Camera - Drone」を選択します。シミュレーションを開始して操縦すると、機体の動きに合わせて景色が変わります。

.. figure:: images/step4-2.png
   :width: 320px
   :align: center
   :alt: 機載カメラから見た景色

   機載カメラから見た景色

「表示」－「ビューの生成」－「シーン」でシーンビューをもう一つ生成します。元のビューをクリックして「Perspective - System」を選び、新しいビューには「Camera - Drone」を指定します。

.. figure:: images/step4-3.png
   :width: 320px
   :align: center
   :alt: 左に機載カメラ、右に機体全体を表示した例

   左に機載カメラ、右に機体全体を表示した例

カメラ画像のシミュレーション
-------------------------------

シミュレーションを停止します。「ファイル」－「新規」からDroneの下にセンサビジュアライザを追加し、AISTSimulatorの下にGLビジョンシミュレータを追加します。

.. figure:: images/step4-4.png
   :width: 320px
   :align: center
   :alt: センサとシミュレータの配置

   センサとシミュレータの配置

.. figure:: images/step4-4-2.png
   :width: 320px
   :align: center
   :alt: カメラに関する設定

   カメラに関する設定

センサビジュアライザの下のCameraにチェックを入れます。GLビジョンシミュレータの「視覚データの記録」をtrueにします。シミュレーションを実行するとカメラデバイスに画像が届きます。

コントローラのソースコード
-----------------------------

次の内容を ``CameraController.cpp`` に保存します。

.. literalinclude:: src/drone/CameraController.cpp
   :language: cpp

``CMakeLists.txt`` に次の行を追加し、ビルドディレクトリで ``make`` を実行します。

.. literalinclude:: src/drone/CMakeLists.txt
   :language: cmake
   :lines: 7-7

コントローラの組み込み
-------------------------

飛行用のコントローラを残したまま、Droneの下にもう一つシンプルコントローラを作ります。モジュールに ``DroneTutorial_CameraController.so`` を指定してプロジェクトを保存します。

.. figure:: images/step4-5.png
   :width: 320px
   :align: center
   :alt: 操縦用と撮影用のコントローラ

   操縦用と撮影用のコントローラ

画像の取得と表示
-------------------

シミュレーションを開始し、ゲームパッドまたは仮想ジョイスティックのBボタン（PlayStationでは○ボタン）を押します。保存に成功するとメッセージビューに次のように表示されます。

.. code-block:: text

   The image of Camera has been saved to "Camera.png".

Choreonoidを起動したディレクトリで画像を開きます。Ubuntuでeogを使う場合は次のようにします。

.. code-block:: bash

   eog Camera.png

プログラムの解説
-------------------

``initialize`` でCameraを取得して ``enableInput`` を呼びます。``control`` ではボタンの前回と今回の状態を比べ、押した瞬間だけ ``constImage()`` で画像を取り出します。画像が空でなければデバイス名に ``.png`` を付けて保存します。

.. note::

   デバイスへ出力する場合は、値を更新した後に ``notifyStateChange()`` を呼びます。
