.. index:: AeroEffects, ロータと床・壁・天井の距離を比較する

AeroEffectsプラグイン
============================================================

.. contents:: 目次
   :local:
   :depth: 2

AeroEffectsプラグインの概要
------------------------------------------------------------

回転翼が面に近づいたときの力の変化を、同じ機体と初期条件で比較します。

本プラグインを利用するには、Choreonoidのビルド時に ``BUILD_AERO_EFFECTS_SAMPLES=ON`` を指定しておきます。本プラグインはBody、CFDプラグインに依存しています。

ロータと床・壁・天井の距離を比較する
--------------------------------------------------------------------------------

付属の機体とコントローラには ``BUILD_DJI_SAMPLE=ON`` （初期設定）が必要です。この例ではロータを備えた飛行ロボットを使用します。プラグイン集に含まれる以下のプロジェクトを読み込んでください。

.. code-block:: text

   sample/AeroEffects/project/GroundEffect-05R.cnoid

CFDを使用するシミュレータの下に空力効果シミュレータアイテムがなければ追加します。

#. GroundEffect-05R を開き、ロータの下に床があることを確認します。
#. 「地面効果」をオフにして短時間実行し、同じ時刻での高さを控えます。
#. 初期状態へ戻し、「地面効果」だけをオンにして比較します。
#. 天井は CeilingEffect-3R、壁は WallEffect-3R に切り替えて同様に試します。

.. figure:: images/AeroEffects-flow.svg
   :align: center
   :alt: ロータと床・壁・天井の距離を比較する際の手順

   ロータと床・壁・天井の距離を比較する際の手順

空力効果シミュレータアイテムの設定
--------------------------------------------------------------------------------------------

シミュレータの下の空力効果シミュレータアイテムを選択し、プロパティビューで計算対象の面を選びます。

.. list-table:: 空力効果シミュレータアイテムの設定
   :header-rows: 1
   :widths: 31 69

   * - 項目
     - 説明
   * - 天井効果
     - 天井に近づいたときの効果を有効にします。初期値はオンです。
   * - 壁効果
     - 壁の近くで生じる効果を有効にします。初期値はオンです。
   * - 地面効果
     - 地面の近くで生じる効果を有効にします。初期値はオンです。

ボディ全体の空力係数の設定
--------------------------------------------------------------------------------------------

ボディファイルの最上位で ``name`` と同じ階層に ``aero_effects`` を記述します。各係数はその下の ``ceiling`` 、``wall`` 、``ground`` に指定します。

.. list-table:: ボディ全体の空力係数の設定
   :header-rows: 1
   :widths: 31 69

   * - 項目
     - 説明
   * - aero_effects
     - ボディファイルの最上位に記載します。ceiling、wall、ground に分けます。
   * - force_coefficient
     - 面の近くで推力に応じて加わる力を調節します。
   * - decay_coefficient
     - ロータ半径に対する距離が増えたときの減衰です。0 以上で、大きいほど速く弱まります。
   * - moment_coefficient
     - 壁の効果で使う回転の強さです。

同梱機体の係数例
--------------------

.. code-block:: yaml

   aero_effects:
     ceiling:
       force_coefficient: 0.287
       decay_coefficient: 1.0
     wall:
       force_coefficient: 0.05
       decay_coefficient: 1.0
       moment_coefficient: 0.05
     ground:
       force_coefficient: 0.485
       decay_coefficient: 1.0

.. figure:: images/rotor.svg
   :align: center
   :alt: 床との距離を変える比較。図は位置関係だけを示します。

   床との距離を変える比較。図は位置関係だけを示します。

関連項目　:doc:`/plugins/cfd-plugin` ・ :doc:`/plugins/unsteady-flow-plugin`
