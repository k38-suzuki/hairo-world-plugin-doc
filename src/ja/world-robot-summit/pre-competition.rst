World Robot Summit 2025 プレ大会
============================================================

.. contents:: 目次
   :local:
   :depth: 2

ここでは、2024年に開催されたプレ大会の競技環境を読み込み、ロボットを自動的に配置する方法を説明します。この機能を利用するには `WRS-Pre-2024 <https://github.com/wrs-frei-simulation/WRS-Pre-2024>`__ が必要です。

競技環境の読み込み（基本編）
-------------------------------

次のコマンドでChoreonoidを起動します。

**ROS 2を使用する場合**

.. code-block:: text

   ros2 run choreonoid_ros choreonoid ~/ros2_ws/src/choreonoid/ext/WRS2024PRE/registration/registration.yaml --wrs-util <mission_name>

**Choreonoidを単独で使用する場合** （``choreonoid/build`` で実行）

.. code-block:: text

   ./bin/choreonoid ../ext/WRS2024PRE/registration/registration.yaml --wrs-util <mission_name>

.. list-table:: ``<mission_name>`` に指定する引数
   :header-rows: 1
   :widths: 32 68

   * - 引数
     - 読み込まれる環境
   * - M1-1
     - M1のエリア1のみを読み込みます。AGX用のAizuSpiderが配置され、ROS 2の ``/joy`` を購読します。
   * - M1-2
     - M1のエリア2のみを読み込みます。AGX用のAizuSpiderが配置され、ROS 2の ``/joy`` を購読します。
   * - M2
     - M2のエリア1～4を読み込みます。ロボットは配置されません。
   * - M2-A1 ～ M2-A4
     - M2の指定したエリアのみを読み込みます。ロボットは配置されません。

競技環境の読み込み（応用編）
-------------------------------

独自のロボットを配置するには、以下の手順で作業を行います。

#. ロボットモデルをコピーします。
#. プロジェクトを作成します。
#. YAMLファイルを作成します。
#. Choreonoidを起動します。

ロボットモデルのコピー
~~~~~~~~~~~~~~~~~~~~~~~~~

#. ``choreonoid/ext/WRS2024PRE/model`` の下に、例えば ``model_<team_name>`` というディレクトリを作成し、モデルのファイル一式をコピーします。
#. Choreonoidを再ビルドします。ROS 2で追加したファイルが認識されない場合は、``--cmake-clean-cache`` オプションを付けてください。
#. ROS 2の場合は ``install`` 以下、単独で使用する場合は ``build/share`` 以下の ``WRS2024PRE/model`` に、作成したディレクトリがあることを確認します。

プロジェクトの作成
~~~~~~~~~~~~~~~~~~~~~

#. Choreonoidを起動し、ビルド先の ``share`` ディレクトリからロボットモデルを読み込みます。ソースディレクトリのモデルを読み込まないようにしてください。
#. 必要なシンプルコントローラやアイテムを設定します。
#. カメラや距離センサ等のデータをROS 2で配信する場合は、ロボットの子アイテムとして **BodyROS2** アイテムを追加します。
#. ``ext/WRS2024PRE/project`` の下に ``project_<team_name>`` 等のディレクトリを作成し、そこにプロジェクト（``.cnoid``）を保存します。
#. 再度Choreonoidをビルドし、``install`` または ``build/share`` 以下にプロジェクトファイルを配置します。

YAMLファイルの編集
~~~~~~~~~~~~~~~~~~~~~~~~~

``registration_test.yaml`` をコピーし、``registration_<team_name>.yaml`` 等の名前を付けます。2行目に、先ほど作成したディレクトリ名と、拡張子を除いたプロジェクト名を記述します。

.. code-block:: text

   robot_list: &RobotList [ <Directory_Name>/<Project_Name_Without_Extension> ]

例えば、``project_team1/my_robot.cnoid`` の場合は次のようになります。

.. code-block:: yaml

   robot_list: &RobotList [ project_team1/my_robot ]

.. list-table:: YAMLファイルの主な設定項目
   :header-rows: 1
   :widths: 32 68

   * - 項目
     - 内容
   * - ``name``
     - 起動時の ``<mission_name>`` に指定する名前です。
   * - ``robot_project``
     - 記述順に読み込み、1台目を左、2台目を右に配置します。
   * - ``start_position``
     - 初期位置を ``[x, y, z]`` の順にメートル単位で指定します。
   * - ``enable_ros``
     - ``true`` にするとJoyの購読機能が自動的に追加されます。1台目は ``/joy`` 、2台目は ``/joy2`` を購読します。

Choreonoidの起動
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   ros2 run choreonoid_ros choreonoid <path/to/yaml> --wrs-util <mission_name>

.. note::

   引数の順序に注意してください。ロボットの位置がずれている場合は、YAMLファイルの ``start_position`` を調整してください。

競技環境の読み込み（予選・決勝）
-----------------------------------

**予選（2024年10月4日）**

.. code-block:: text

   ros2 run choreonoid_ros choreonoid ~/ros2_ws/src/choreonoid/ext/WRS2024PRE/registration/registration_20241004.yaml

**決勝（2024年10月5日）**

.. code-block:: text

   ros2 run choreonoid_ros choreonoid ~/ros2_ws/src/choreonoid/ext/WRS2024PRE/registration/registration_20241005.yaml

起動後、WRSUtilバーでエリアを選択し、「ミッションの構築」を押します。2024年のプレ大会では「Open Project」と表示されていた操作です。
