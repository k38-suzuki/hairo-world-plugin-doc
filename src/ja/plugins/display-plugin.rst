.. index:: Display, TextDisplay, 電光掲示板

Displayプラグイン
============================================================

.. contents:: 目次
   :local:
   :depth: 2

Displayプラグインの概要
------------------------------------------------------------

ボディのリンクに文字を表示するパネルを取り付けます。例えば、通路の入口に案内板を置いたり、移動するロボットに運転状態を表示したりできます。パネルの位置や向きはリンクの動きに従います。

本プラグインはBodyプラグインに依存しています。``BUILD_HAIRO_WORLD_PLUGIN`` が **ON** であれば一緒にビルドされます。個別のビルド設定はありません。

.. figure:: images/TextDisplay.png
   :align: center
   :alt: 上段にゲート名、中段に開閉状態と時刻、下段に通行案内を表示した掲示板

   複数のTextDisplayを組み合わせた例。上段は通常の文字、中段と下段はドットマトリクスで表示しています。

案内板を配置する
------------------------------------------------------------

次の内容を ``Sign.body`` として保存します。パネルの中心を地面から1 mの高さに置き、正面をY軸の負の方向に向けます。

.. code-block:: yaml

   format: ChoreonoidBody
   format_version: 2.0
   name: Sign
   links:
     -
       name: Base
       joint_type: fixed
       elements:
         -
           type: TextDisplay
           name: Panel
           translation: [ 0, 0, 1 ]
           rotation: [ 1, 0, 0, 90 ]
           text: "GATE OPEN"
           columns: 9
           color: [ 0, 1, 0 ]
           display_type: dot_matrix
           display_mode: steady

#. ワールドアイテムを選択し、「ファイル」-「読み込み」-「ボディ」から ``Sign.body`` を読み込みます。
#. アイテムツリーでSignにチェックを入れ、シーンビューでY軸の負の側から見ます。黒いパネルに緑色で「GATE OPEN」と表示されます。
#. 既存の機体に取り付ける場合は、対象リンクの ``elements`` に上記のTextDisplayの項目だけを追加し、取付位置と姿勢を調整します。

点滅とスクロールを試す
------------------------------------------------------------

シミュレーションを停止し、上の例の ``display_mode: steady`` を次の2行に置き換えます。ファイルを保存してボディを読み込み直し、ワールドの下にAISTシミュレータを置いてシミュレーションを開始します。

.. code-block:: yaml

   display_mode: blink
   blink_interval: 0.5

文字が0.5秒ごとに点灯と消灯を繰り返します。点滅とスクロールはシミュレーション時刻に従うため、開始前や一時停止中は表示が変化しません。

次に、上記の2行を次の3行に置き換え、同じ手順で開始します。

.. code-block:: yaml

   display_mode: scroll
   scroll_direction: up
   scroll_interval: 0.05

文字列が下から上へ移動します。``down`` では上から下へ移動します。左右に流す場合は ``left`` または ``right`` を指定します。縦方向と横方向では1回に移動する量が異なります。詳しくは :ref:`text-display` を参照してください。

ボディファイルの表示デバイスの設定
--------------------------------------------------------------------------------------------

表示パネルを取り付けるリンクの ``elements`` に ``type: TextDisplay`` のノードを追加します。取付位置と姿勢の指定方法は :ref:`device-common-fields` を参照してください。

.. index:: TextDisplay

.. _text-display:

デバイス「TextDisplay」の設定
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

リンクに1行の表示パネルを取り付けます。パネルの中心がデバイスの原点で、正面はローカルZ軸の正方向、上はY軸の正方向です。

.. list-table:: デバイス「TextDisplay」のフィールド
   :header-rows: 1
   :widths: 26 22 52

   * - フィールド
     - 初期値
     - 内容
   * - ``on``
     - ``true``
     - 文字の表示を切り替えます。消灯中もパネルは残ります。
   * - ``text``
     - ``""``
     - 空白を含む印字可能なASCII文字を64文字まで指定します。日本語や改行は使えません。
   * - ``text_height``
     - ``0.1``
     - 文字の高さを m 単位で指定します。0より大きい値を指定します。
   * - ``columns``
     - ``16``
     - 1行に表示する文字数を1～64の整数で指定します。文字の高さとともにパネル幅が決まります。
   * - ``color``
     - ``[ 1, 1, 1 ]``
     - 文字色です。赤、緑、青の順に各成分を0～1で指定します。
   * - ``background_color``
     - ``[ 0, 0, 0 ]``
     - パネルの背景色です。文字色と同じ形式で指定します。
   * - ``display_type``
     - ``normal``
     - ``normal`` は通常の文字、``dot_matrix`` は点の集まりで文字を描きます。
   * - ``display_mode``
     - ``steady``
     - ``steady`` は常時表示、``blink`` は点滅、``scroll`` はスクロールです。
   * - ``blink_interval``
     - ``0.5``
     - 点灯と消灯を切り替える間隔を秒単位で指定します。0より大きい値を指定します。
   * - ``scroll_interval``
     - ``0.2``
     - 1ステップの時間を秒単位で指定します。0より大きい値を指定します。
   * - ``scroll_direction``
     - ``left``
     - 文字の移動方向を ``left`` （左）、``right`` （右）、``up`` （上）、``down`` （下）から選びます。

常時表示と点滅では、先頭から ``columns`` 文字までを表示します。横スクロールでは1ステップに1文字ずつ移動し、末尾の後にパネル幅の空白を挟んで繰り返します。縦スクロールでは文字列を ``columns`` 文字ずつに区切り、各行が32ステップでパネルを通過します。

コントローラから表示を変える
------------------------------------------------------------

コントローラを ``CnoidDisplayPlugin`` にリンクし、``<cnoid/TextDisplay>`` をインクルードします。SimpleControllerでは、初期化時に ``io->body()->findDevice<cnoid::TextDisplay>("Panel")`` でデバイスを取得し、見つかったことを確認します。次の例では、取得したデバイスを ``panel`` として、通行を止めるときに表示を切り替えます。

.. code-block:: cpp

   if(panel->setText("STOP")){
       panel->setColor(cnoid::Vector3(1, 0, 0));
       panel->setMode(cnoid::TextDisplay::Blink);
       panel->on(true);
       panel->notifyStateChange();
   }

関連項目　:doc:`/plugins/world-edit-plugin` ・ :doc:`/plugins/file-browser-plugin`
