.. index:: VisualMarker, ArUcoMarker, QRMarker, QRコード

VisualMarkerプラグイン
============================================================

.. contents:: 目次
   :local:
   :depth: 2

VisualMarkerプラグインの概要
------------------------------------------------------------

ボディのリンクにQRコードやArUcoマーカを表示し、シミュレーション中に表示内容を切り替えます。コントローラからQRコードの画像を生成したり、カメラ画像から文字列を読み取ったりすることもできます。

本プラグインはBodyプラグインに依存しています。Ubuntuではプラグイン集の ``misc/script/`` で ``./install-opencv-dev.sh`` を実行し、Choreonoidのビルド時に ``BUILD_VISUAL_MARKER_PLUGIN=ON`` を指定します。

ボディにQRコードを表示する
------------------------------------------------------------------------------------------------

#. ボディファイルのコピーを作り、表示するリンクの ``elements`` に次節のデバイスを追加します。
#. ファイルを読み込み、ボディのチェックをオンにします。表示面を正面から見て、コードが見えることを確認します。
#. ``text`` を ``Valve_B`` に変更し、再読み込みしてパターンの変化を確認します。

.. figure:: images/QRMarker.png
   :align: center
   :width: 280px
   :alt: パネルの正面に表示されたValve_AのQRコード

   Valve_Aを表示したパネル

QRMarkerデバイスの設定
------------------------------------------------------------

ボディファイル（``.body``）の ``links`` で、取り付けるリンクの ``elements`` に次のように記述します。表示面はデバイスのXY平面で、正面はZ軸の正方向です。

.. code-block:: yaml

   -
     type: QRMarker
     name: QR1
     translation: [ 0, -0.021, 0.35 ]
     rotation: [ 1, 0, 0, 90 ]
     size: 0.4
     text: "Valve_A"
     max_text_bytes: 32
     on: true

.. list-table:: QRMarkerデバイスの表示設定
   :header-rows: 1

   * - 項目
     - 意味
     - 初期値
   * - ``size``
     - 余白を含む正方形の一辺の長さ（m）。正の値を指定します。
     - 0.2
   * - ``text``
     - QRコードに変換するUTF-8の文字列です。
     - 空文字列
   * - ``max_text_bytes``
     - 文字列の上限（バイト）。初期設定のMでは1～2331の整数を指定します。
     - 256
   * - ``on``
     - trueで点灯し、falseで消灯します。
     - true

コントローラでQRコードを生成して読み取る
------------------------------------------------------------

コントローラのリンク先に ``CnoidVisualMarkerPlugin`` を追加します。次の例では、生成した画像を読み取ると ``text`` に ``Valve_A`` が入ります。

.. code-block:: cpp

   #include <cnoid/QRCode>

   auto image = cnoid::generateQRCode("Valve_A");
   auto text = cnoid::readQRCode(image);

カメラの画像を使う場合は、初期化時に ``io->enableInput(camera)`` を呼び、制御中に ``cnoid::readQRCode(camera->image())`` で読み取ります。複数のコードを読み取った場合は最初の文字列を返します。

パネルの表示を変更するには、``<cnoid/QRMarker>`` をインクルードし、QRMarkerデバイスの ``setText()`` で文字列を、``on()`` で点灯状態を設定します。変更後に ``notifyStateChange()`` を呼びます。

誤り訂正とArUcoMarkerの設定
------------------------------------------------------------------------------------------------

QRMarkerの ``error_correction_level`` はL、M（初期値）、Q、Hです。文字列の上限は順に2953、2331、1663、1273バイトです。上限に合わせて ``max_text_bytes`` を指定します。

ArUcoマーカを表示するには、デバイスの ``type`` を ``ArUcoMarker`` にし、文字列の代わりに ``dictionary`` と ``marker_id`` を指定します。初期値は ``DICT_4X4_50`` と0で、この辞書では0～49を使用できます。初期サイズは0.2 m、表示はオンです。

「ツール」-「マーカランダマイザ」を開き、対象ワールドと出力先を選んで「生成」を押します。QRコードの文字列は初期設定で英大文字と数字の8文字です。ArUcoのIDも生成されます。出力したCSVで対応を確認します。シミュレーション開始時の自動生成は初期設定でオフです。
