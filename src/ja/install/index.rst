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
   * - BUILD_CPR_SAMPLES
     - Clearpath Roboticsのモデルを用意します。
   * - BUILD_NARREC_SAMPLES
     - NARRECの環境モデルを用意します。
   * - BUILD_SCENE_EFFECTS_PLUGIN
     - WRSの競技パッケージが参照するシーン効果を組み込みます。
   * - BUILD_WRS2018
     - 2024年版、2025年版の配布物で共通の前提となるサンプルです。

機能が見つからない場合
--------------------------

まずメッセージビューで起動時のプラグイン読み込み結果を確認します。たとえば「ボディジェネレータ」は「ツール」にあります。一方、デバイスの調整はボディを右クリックしたときだけ表示されます。目的の機能がないときは下表のビルド設定を確認します。

ソースから用意する場合
--------------------------

Ubuntu で Choreonoid 本体のビルド環境が準備済みの場合の例です。ソース直下の ext/hairo-world-plugin にプラグイン集を置き、Choreonoid のソース直下で実行します。通常の利用者が毎回行う作業ではありません。

.. code-block:: bash

   cmake -S . -B build -DENABLE_GUI=ON -DENABLE_GETTEXT=ON -DBUILD_HAIRO_WORLD_PLUGIN=ON -DBUILD_GL_VISION_SIMULATOR_PLUGIN=ON -DBUILD_SIMPLE_CONTROLLER_SAMPLES=ON
   cmake --build build -j4
   build/bin/choreonoid sample/SimpleController/Tank.cnoid

.. note::

   追加機能は表の変数を -D変数名=ON の形で cmake の設定に加え、ビルドをやり直します。ライブラリがない場合は先に準備します。指定したプラグインだけをビルドすると、モデルやコントローラがまだ作成されていない場合があります。

プラグイン別の設定
----------------------

.. list-table:: ファイルと画面
   :header-rows: 1
   :widths: 25 31 44

   * - プラグイン
     - 有効にする項目
     - 必要な機能
   * - :doc:`/plugins/file-browser-plugin`
     - 共通設定
     - Body
   * - :doc:`/plugins/system-ui-plugin`
     - 共通設定
     - 本体
   * - :doc:`/plugins/resource-monitor-plugin`
     - 共通設定
     - Body
   * - :doc:`/plugins/world-edit-plugin`
     - 共通設定
     - Body
   * - :doc:`/plugins/tpv-camera-plugin`
     - 共通設定
     - Body

.. list-table:: ボディと領域
   :header-rows: 1
   :widths: 25 31 44

   * - プラグイン
     - 有効にする項目
     - 必要な機能
   * - :doc:`/plugins/body-generator-plugin`
     - 共通設定
     - Body
   * - :doc:`/plugins/simple-collider-plugin`
     - 共通設定
     - Body
   * - :doc:`/plugins/cfd-plugin`
     - 共通設定
     - Body、SimpleCollider
   * - :doc:`/plugins/vfx-plugin`
     - BUILD_GL_VISION_SIMULATOR_PLUGIN
     - Body、GLVisionSimulator、SimpleCollider
   * - :doc:`/plugins/netem-plugin`
     - 共通設定
     - Body、SimpleCollider
   * - :doc:`/plugins/openal-plugin`
     - BUILD_OPEN_AL_PLUGIN
     - Body、CFD

.. list-table:: 実験と記録
   :header-rows: 1
   :widths: 25 31 44

   * - プラグイン
     - 有効にする項目
     - 必要な機能
   * - :doc:`/plugins/task-edit-plugin`
     - 共通設定
     - Body、SimpleCollider
   * - :doc:`/plugins/wrs-util-plugin`
     - 共通設定
     - Body
   * - :doc:`/plugins/motion-capture-plugin`
     - 共通設定
     - Body
   * - :doc:`/plugins/motion-log-plugin`
     - 共通設定
     - Body

.. list-table:: 入力と制御
   :header-rows: 1
   :widths: 25 31 44

   * - プラグイン
     - 有効にする項目
     - 必要な機能
   * - :doc:`/plugins/joystick-adapter-plugin`
     - 共通設定
     - Body
   * - :doc:`/plugins/joystick-action-plugin`
     - 共通設定
     - 本体
   * - :doc:`/plugins/pytorch-plugin`
     - BUILD_PYTORCH_PLUGIN
     - Body

.. list-table:: サンプル ― 機体と計測
   :header-rows: 1
   :widths: 25 31 44

   * - プラグイン
     - 有効にする項目
     - 必要な機能
   * - :doc:`/plugins/device-tuner-plugin`
     - BUILD_DEVICE_TUNER_SAMPLE
     - Body
   * - :doc:`/plugins/aero-effects-plugin`
     - BUILD_AERO_EFFECTS_PLUGIN
     - Body、CFD
   * - :doc:`/plugins/lift-sample-plugin`
     - BUILD_LIFT_SAMPLE
     - Body、CFD
   * - :doc:`/plugins/unsteady-flow-plugin`
     - BUILD_UNSTEADY_FLOW_SAMPLE
     - Body、CFD
   * - :doc:`/plugins/joint-planner-plugin`
     - BUILD_JOINT_PLANNER_PLUGIN
     - Body、OMPL
   * - :doc:`/plugins/frechet-distance-plugin`
     - BUILD_FRECHET_DISTANCE_SAMPLE
     - Body
   * - :doc:`/plugins/radio-sample-plugin`
     - BUILD_RADIO_SAMPLE
     - Body、SimpleCollider
   * - :doc:`/plugins/phits-plugin`
     - BUILD_PHITS_PLUGIN
     - Body

.. list-table:: サンプル ― 周辺機器とサービス
   :header-rows: 1
   :widths: 25 31 44

   * - プラグイン
     - 有効にする項目
     - 必要な機能
   * - :doc:`/plugins/ally-plugin`
     - BUILD_ALLY_PLUGIN
     - JoystickAdapter
   * - :doc:`/plugins/openxr-plugin`
     - BUILD_OPEN_XR_PLUGIN
     - 本体
   * - :doc:`/plugins/zbar-plugin`
     - BUILD_ZBAR_PLUGIN
     - Body
   * - :doc:`/plugins/icon-preview-plugin`
     - BUILD_ICON_PREVIEW_SAMPLE
     - Body
   * - :doc:`/plugins/s3-client-plugin`
     - BUILD_S3_CLIENT_PLUGIN
     - 本体
   * - :doc:`/plugins/s3-sample1-plugin`
     - BUILD_S3_CLIENT_PLUGIN
     - S3Client

追加で準備するもの
----------------------

.. list-table:: 外部機能と環境
   :header-rows: 1
   :widths: 31 69

   * - 項目
     - 説明
   * - VFX
     - BUILD_GL_VISION_SIMULATOR_PLUGINを有効にします。
   * - PHITS
     - Tankの例ではBUILD_GL_VISION_SIMULATOR_PLUGINとBUILD_PHITS_SAMPLESを有効にします。外部計算には別途実行環境が必要です。
   * - QAD
     - ENABLE_QADとBUILD_QAD_SAMPLESを有効にします。
   * - JointPlanner
     - BUILD_OMPL_PLUGIN と OMPL を用意します。
   * - Netem
     - Linux の iproute2、polkit、Python 3、専用ヘルパーを使います。
   * - OpenAL
     - UNIX 系で OpenAL の開発用ライブラリを用意します。
   * - PyTorch
     - LibTorchを用意し、PYTORCH_DIRを設定します。
   * - SpotRL
     - BUILD_PYTORCH_PLUGIN を有効にすると、Spotのモデルも利用できます。
   * - OpenXR
     - Linux で X11、OpenGL、GLX、OpenXR。仮想機器では Monado も使用します。
   * - S3Client
     - AWS CLI v2をインストールします。
   * - S3Sample1
     - 接続先のサービスを別途用意します。
   * - ZBar
     - UNIX系の環境でzbarimgを使用します。
   * - Ally
     - Linuxで利用できます。

準備用のスクリプト
----------------------

プラグイン集の ``misc/script/`` に install-openal-dev.sh、install-libtorch.sh、install-openxr-ubuntu.sh、install-aws-cli-v2.sh、install-netem-helper.sh があります。対象 OS と変更内容を確認し、必要なものだけを管理者と準備してください。
