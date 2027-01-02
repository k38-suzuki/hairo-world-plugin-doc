ステップ0　ドローンモデルの作成
===================================

.. contents:: 目次
   :local:
   :depth: 2

Droneモデル
-------------------

次の機体を作ってみましょう。4つのロータで機体を支え、胴体にカメラ、慣性計測装置（IMU）、バッテリを搭載します。

.. figure:: images/step0-1.png
   :width: 320px
   :align: center
   :alt: Droneの外観

   Droneの外観

モデルの基本構成
-------------------

ひとまとまりで動く部分をリンクといいます。胴体CHASSISを根元にして、右前、左前、左後、右後の順にロータのリンクを取り付けます。各ロータには外観を表す形状と、推力を発生させるデバイスを用意します。

.. figure:: images/step0-2.png
   :width: 320px
   :align: center
   :alt: 胴体と4つのロータ

   胴体と4つのロータ

モデルファイルの準備
-----------------------

テキストエディタで ``drone.body`` を作成します。以下の例を順に書き加えてください。全体の字下げは :doc:`drone` で確認できます。

YAMLの書き方
-------------------

項目名と値はコロンと空白で区切ります。同じ階層の項目は行頭の空白をそろえます。列挙する場合は各要素をハイフンで始めます。数値の組は角括弧で囲み、コンマで区切ることもできます。エディタの強調表示をYAMLにすると、記述を確認しやすくなります。

ヘッダの記述
------------------

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 1-5

``format`` はファイル形式、``formatVersion`` はそのバージョン、``angleUnit`` は角度の単位、``name`` は読み込み時のモデル名です。教材は1.0形式で角度を度で表します。2.0形式では単位は度に固定され、``format_version`` のように単語を下線でつなぎます。

リンクの記述
------------------

``links`` の下に全リンクを同じ深さで列挙します。最初にルートリンクを記述し、子リンクの ``parent`` で親子関係を表します。

Linkノード
------------------

.. list-table:: リンクの設定項目
   :header-rows: 1
   :widths: 32 68

   * - キー
     - 内容
   * - name
     - リンク名
   * - parent
     - 親リンクの名前
   * - translation
     - 親から見た原点の位置（m）
   * - rotation
     - 回転軸と回転角
   * - jointType
     - 関節の種類
   * - jointAxis
     - 関節の回転軸または移動方向
   * - jointRange
     - 関節変位の範囲
   * - jointId
     - 関節の識別番号
   * - centerOfMass
     - リンク座標系での重心位置（m）
   * - mass
     - 質量（kg）
   * - inertia
     - 重心まわりの慣性行列（kg·m²）
   * - elements
     - 形状、デバイス等

胴体リンクの記述
-------------------

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 6-16

ルートリンクの設定
---------------------

CHASSISには親がありません。``translation`` で世界座標の原点から3 cm上に置き、``jointType`` を ``free`` として空間を自由に移動、回転できるようにします。

剛体パラメータの記述
-----------------------

重心をリンク原点に置き、質量を0.093 kgとします。慣性行列は3行3列を上の行から順に記述します。この例では対角成分以外は0です。

胴体の形状
------------------

``Shape`` の ``geometry`` に直方体の寸法を、``appearance`` に材質を記述します。2本の細い棒を正負42度ずつ回して交差させ、上に半透明の箱を重ねます。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 17-36

.. list-table:: マテリアルの設定
   :header-rows: 1
   :widths: 32 68

   * - キー
     - 内容
   * - ambient
     - 環境光の反射
   * - diffuse
     - 拡散反射色
   * - emissive
     - 自己発光色
   * - specular
     - 鏡面反射色
   * - specular_exponent
     - 光沢の集中度
   * - shininess
     - 光沢の強さ
   * - transparency
     - 透明度。0は不透明、1は透明です。

作成途中のモデルの確認
-------------------------

ファイルを保存し、「ファイル」－「読み込み」からボディとして読み込みます。アイテムツリーでDroneにチェックを入れ、胴体が図のようになっているか確認します。読み込めない場合はメッセージビューでエラー箇所を確認します。

.. figure:: images/step0-3.png
   :width: 320px
   :align: center
   :alt: 胴体の表示

   胴体の表示

アンカーの設定
------------------

``&BodyAppearance`` を付けると、後続の形状からこの材質を参照できます。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 26-26

elementsの記述
-------------------------

形状を追加するときは ``elements`` 内の他の形状とハイフンの位置をそろえます。デバイスもこのリストに追加します。

エイリアスの利用
-------------------

2本目の棒では ``*BodyAppearance`` と記述します。これでアンカー側の色を変えると両方の色が変わります。

デバイスの記述
------------------

コントローラからデバイスを指定できるよう、種類と名前を設定します。以下の3つはCHASSISに取り付けます。

カメラの記述
------------------

.. list-table:: Cameraノード
   :header-rows: 1
   :widths: 32 68

   * - キー
     - 内容
   * - type
     - Camera
   * - format
     - COLOR（カラー）、DEPTH（深度）、COLOR_DEPTH（両方）、POINT_CLOUD（点群）、COLOR_POINT_CLOUD（色付き点群）
   * - lens_type
     - カラー用のレンズ。NORMAL、FISHEYE、DUAL_FISHEYEから選びます。
   * - on
     - 電源の入切（true、false）
   * - width
     - 画像の幅（画素）
   * - height
     - 画像の高さ（画素）。魚眼では幅から決まります。
   * - field_of_view
     - 画角。DUAL_FISHEYEでは指定しません。
   * - near_clip_distance
     - 手前の描画限界（m）
   * - far_clip_distance
     - 奥の描画限界（m）
   * - frame_rate
     - 1秒あたりの画像枚数
   * - optical_frame
     - 光学座標系。gl、cv、roboticsから選びます。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 37-53

カメラの位置と姿勢
---------------------

標準のgl座標系では手前から奥が−Z、上が＋Yです。roboticsでは前が＋X、上が＋Zです。例ではカメラを前方に32.5 mm移動し、2つの回転を組み合わせてレンズを機首に向けます。

カメラの形状
------------------

カメラの ``elements`` に円柱を追加します。機首に小さなレンズが見えることを確認してください。

.. figure:: images/step0-4.png
   :width: 320px
   :align: center
   :alt: 機首のカメラ

   機首のカメラ

IMUの記述
------------------

.. list-table:: IMUノード
   :header-rows: 1
   :widths: 32 68

   * - キー
     - 内容
   * - type
     - IMU
   * - max_acceleration
     - 各軸の加速度の上限（m/s²）
   * - max_angular_velocity
     - 角速度の上限（rad/s）

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 54-58

バッテリの記述
------------------

機体に :ref:`BatteryDevice <device-batterydevice>` を追加します。ここでは、満充電時の容量（``maxCapacity``）を 1100 mAh、消費電流（``current``）を 5077 mA とします。デバイスの設定表にある ``max_capacity`` は、この例の ``maxCapacity`` と同じ項目です。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 59-63

ロータリンクの記述
---------------------

ここからは ``links`` に戻ります。右前のROTOR_FRの親をCHASSISとします。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 64-80

リンクの相対位置
-------------------

胴体から前に40 mm、右に45 mm、上に15 mmの位置です。ワイヤフレーム表示に切り替えると、箱の内側のロータも確認できます。

.. figure:: images/step0-5.png
   :width: 320px
   :align: center
   :alt: ワイヤフレームで見たロータ

   ワイヤフレームで見たロータ

関節の記述
------------------

回転関節を試すには、右前の ``jointType: fixed`` を一時的に次の設定に置き換えます。直動関節の場合は ``prismatic`` とし、移動方向を指定します。

.. code-block:: yaml

   jointType: revolute
   jointAxis: -Z
   jointRange: unlimited
   jointId: 0

関節動作の確認
------------------

モデルを再読み込みし、関節変位ビューでIDが0のスライダを動かします。可動範囲を制限しないとスライダは−360度から＋360度まで動きます。

.. figure:: images/step0-6.png
   :width: 320px
   :align: center
   :alt: 関節変位ビュー

   関節変位ビュー

シーンビューの編集モードでドラッグしても回転を確認できます。確認後は配布モデルの固定関節に戻します。

.. figure:: images/step0-7.png
   :width: 320px
   :align: center
   :alt: 関節を動かした状態

   関節を動かした状態

RigidBodyノード
---------------------------

リンクを複数の剛体に分けて記述する場合は、それぞれのRigidBodyに重心、質量、慣性行列を持たせます。リンク全体の値は各剛体の配置から計算されます。

Transformノード
---------------------------

複数の要素をまとめて移動するときは、Transformの ``elements`` に入れます。次の例ではZ軸まわりに90度回し、前方へ20 cm移動します。

.. code-block:: yaml

   rotation: [ 0, 0, 1, 90 ]
   translation: [ 0.2, 0, 0 ]

変換パラメータ
------------------

RigidBody等の位置と姿勢を個別に変える場合は、そのノードに直接 ``translation`` と ``rotation`` を記述できます。

右前のロータ
------------------

推力の向きはリンク座標系の＋Zです。円柱と同じ階層にRotorを追加します。

右前のロータの名前を ``Rotor_FR`` とし、``symbol: false`` で推力方向の記号を非表示にします。推力の範囲や補正値については :ref:`デバイス「Rotor」の設定 <device-rotor>` を参照してください。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 81-81

左前のロータ
------------------

Y座標の符号を変え、右前の形状とデバイスを参照して名前を変更します。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 82-95

左後のロータ
------------------

X座標を負にし、後方のロータを見分けられるように色を変えます。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 96-113

右後のロータ
------------------

後方の形状を再利用し、X、Y座標をともに負にします。保存して再読み込みし、図と見比べてください。

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 114-127

.. figure:: images/step0-8.png
   :width: 320px
   :align: center
   :alt: 完成したDroneモデル

   完成したDroneモデル
