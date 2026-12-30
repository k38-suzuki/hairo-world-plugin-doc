インストール
========================

ソースコードの入手
--------------------------

日本原子力研究開発機構（JAEA）のソフトウェア管理方針の変更に伴い、HAIROWorldPluginはGitHubでの一般公開を終了し、利用申込に基づいて配布されています。以下の申込書をダウンロードしてください。

:download:`利用申込書のダウンロード（PDF） <application-form.pdf>`

#. PDFの灰色の欄に必要事項を入力します。印刷せず、PDFのまま提出してください。
#. 利用申込書と誓約書の **2か所** に署名します。Acrobatで署名欄をクリックし、自己署名デジタルIDの作成を選びます。氏名とメールアドレスを入力し、作成したIDをファイルに保存して署名します。デジタルIDの使い方が分からない場合は、手書きの署名を画像にして貼り付けることもできます。
#. 所属と氏名が分かるようにファイル名を変更します。例えば、``利用申込書__HAIROWorldPlugin(ヤマト大学 佐々木サトシ).pdf`` とします。
#. 記入したPDFをメールに添付し、``suzuki.kenta38[a]jaea.go.jp`` 宛てに送付します。送信時には ``[a]`` を ``@`` に置き換えてください。

申込が受理されると、JAEAの担当者からダウンロード方法を記載したメールが届きます。取得したソースコードを展開し、Choreonoidのソースディレクトリ直下の ``ext`` に置きます。

.. code-block:: text

   choreonoid/
   ├─ CMakeLists.txt
   ├─ ext/
   │  └─ hairo-world-plugin/
   │     ├─ CMakeLists.txt
   │     ├─ src/
   │     ├─ sample/
   │     └─ misc/script/
   └─ build/

CMakeによるビルドの設定
------------------------------------

Choreonoidのビルドディレクトリ（上の例では ``choreonoid/build`` ）で次のコマンドを実行します。

.. code-block:: bash

   cmake ..

末尾のピリオドは2つです。これで一つ上のディレクトリを指定します。CMakeが必要なライブラリを確認し、Makefileを更新します。

続いて、同じディレクトリで次のコマンドを実行します。

.. code-block:: bash

   ccmake ..

``BUILD_HAIRO_WORLD_PLUGIN`` を **ON** にします。設定を変更した場合は、``c`` キーで構成し、``g`` キーでMakefileを生成します。

.. note::

   旧版のインストール手順には、2022年12月21日の更新でこの設定を廃止し、Choreonoidと一緒に自動でビルドするようになったと記載されています。本書の対象版ではこの設定があり、初期値は **ON** です。以前の設定が **OFF** のまま残っている場合は **ON** に変更してください。

Choreonoidのビルドとインストール
--------------------------------------------

Makefileが生成されたら、ビルドディレクトリで次のコマンドを実行します。

.. code-block:: bash

   make

ビルドした場所から起動する場合は、インストールを省略できます。インストールする場合は、CMakeの設定時に ``CMAKE_INSTALL_PREFIX`` で書き込み可能な場所を指定し、ビルド後にChoreonoidのソースディレクトリ直下で ``cmake --install build`` を実行します。詳しくは `Choreonoidのビルド方法 <https://choreonoid.org/ja/manuals/latest/install/build-ubuntu.html>`__ を参照してください。

実習とサンプルのビルド設定
----------------------------------------

.. list-table:: 実習で追加する設定
   :header-rows: 1
   :widths: 32 68

   * - 設定項目
     - 用途
   * - BUILD_SIMPLE_CONTROLLER_SAMPLES
     - Tankの操縦とカメラ画像の保存例に使用します。
   * - BUILD_DJI_SAMPLE
     - SimpleTelloとTelloJoystickControllerを用意します（初期設定はON）。
   * - BUILD_BOSDYN_SAMPLES
     - SpotとSpotArmの操縦例を用意します。
   * - BUILD_KINOVA_SAMPLES
     - Gen2、Gen3、Gen3liteの操縦例を用意します。
   * - BUILD_VISUAL_MARKER_PLUGIN
     - QRコードとArUcoマーカを表示します。OpenCVが必要です。
   * - BUILD_WRS_SESSION_EXTENSION_PLUGIN
     - VisualMarkerと併用してセッションにマーカリストを保存します。
   * - BUILD_PYTHON_EXTENSION_PLUGIN
     - PythonTankを用意します。ENABLE_PYTHONとnanobindが必要です。
   * - BUILD_NARREC_SAMPLES
     - MockupStairsとRobotTestPoolを用意します（初期値はOFF）。
   * - BUILD_SCENE_EFFECTS_PLUGIN
     - WRSの競技パッケージが参照するシーン効果を組み込みます。
   * - BUILD_WRS2018
     - 2024年版、2025年版の配布物で共通の前提となるサンプルです。

機能が見つからない場合
--------------------------

まずメッセージビューで起動時のプラグイン読み込み結果を確認します。たとえば「ボディジェネレータ」は「ツール」にあります。一方、デバイスの調整はボディを右クリックしたときだけ表示されます。

ソースから用意する場合
--------------------------

Ubuntu で Choreonoid 本体のビルド環境が準備済みの場合の例です。ソース直下の ext/hairo-world-plugin にプラグイン集を置き、Choreonoid のソース直下で実行します。通常の利用者が毎回行う作業ではありません。

.. code-block:: bash

   cmake -S . -B build -DENABLE_GUI=ON -DENABLE_GETTEXT=ON -DBUILD_HAIRO_WORLD_PLUGIN=ON -DBUILD_GL_VISION_SIMULATOR_PLUGIN=ON -DBUILD_SIMPLE_CONTROLLER_SAMPLES=ON
   cmake --build build -j4
   build/bin/choreonoid sample/SimpleController/Tank.cnoid

.. note::

   追加機能を有効にするには、各プラグインのビルドオプションを ``-D変数名=ON`` の形で cmake の設定に加え、ビルドをやり直します。ライブラリがない場合は先に準備します。指定したプラグインだけをビルドすると、モデルやコントローラがまだ作成されていない場合があります。

準備用のスクリプト
----------------------

プラグイン集の ``misc/script/`` ディレクトリで、利用する機能に必要なコマンドだけを実行します。

.. list-table:: 機能ごとの準備用スクリプト
   :header-rows: 1
   :widths: 38 62

   * - 実行コマンド
     - 用途
   * - ``./install-openal-dev.sh``
     - OpenALとALUTの開発用ライブラリをインストールします。
   * - ``./install-opencv-dev.sh``
     - VisualMarker用にOpenCVの開発用パッケージ（libopencv-dev、libopencv-contrib-dev）をインストールします。
   * - ``./install-libtorch.sh``
     - PyTorchで使用するLibTorchを準備します。
   * - ``./install-aws-cli-v2.sh``
     - S3Clientで使用するAWS CLI v2をインストールします。
   * - ``./install-rustfs.sh``
     - S3Sample1のローカル接続先として使うRustFSをインストールします。
   * - ``./install-netem-helper.sh``
     - Netemで通信条件を変更するためのヘルパーを管理者権限でインストールします。
