HAIROWorldプラグインマニュアル
==============================================

はじめに
------------------

HAIROWorldプラグインは、日本原子力研究開発機構（JAEA）が開発したChoreonoidの拡張機能です。廃炉作業に用いるロボットの研究開発のために、作業現場の様子や遠隔操作の条件をシミュレーション上で再現できます。

本マニュアルでは、Choreonoidに付属の **Tank.cnoid** を主な例として、ロボットの配置、シミュレーション環境の設定、動作の記録などの手順を説明します。

HAIROWorldPluginの主な機能を動画で紹介します（33秒・音声なし）。

.. raw:: html

   <video controls playsinline preload="none" width="1280" style="max-width: 100%; height: auto;"
          aria-label="HAIROWorldPluginの紹介動画" poster="../media/hairoworld-intro.jpg">
     <source src="../media/hairoworld-intro.webm" type="video/webm">
     <a href="../media/hairoworld-intro.webm">HAIROWorldPluginの紹介動画 (WebM)</a>
   </video>

動作環境
~~~~~~~~~~~~~~~~~~

HAIROWorldプラグインはChoreonoidの開発版に合わせて開発されています。2026年3月時点の対応バージョンはChoreonoid 2.4で、対象OSは **Ubuntu 22.04 LTS** および **Ubuntu 24.04 LTS** です。

その他のOS、ディストリビューション、バージョン、アーキテクチャはサポートの対象外です。Ubuntuをベースとする他のディストリビューションでは、ビルドに成功しても動作は保証されません。VMwareやVirtualBoxなどの仮想マシン上での動作も保証されません。

免責事項
------------------

HAIROWorldプラグインの利用に伴って生じたトラブル、損失および損害について、日本原子力研究開発機構（JAEA）は一切の責任を負いません。利用者ご自身の責任でご利用ください。

使い始める前に
------------------

プラグイン集のファイルは、特に断りのない限り ``ext/hairo-world-plugin`` からの相対パスで示します。導入方法は :doc:`/install/index` 、用途別の一覧は :doc:`/plugins/index` を参照してください。

.. toctree::
   :maxdepth: 1

   about/index
   install/index

プラグインとチュートリアル
-------------------------------------------

.. toctree::
   :maxdepth: 1

   plugins/index
   samples/index
   simulation/drone-tutorial/index

World Robot Summit
---------------------------------------

.. toctree::
   :maxdepth: 1

   world-robot-summit/pre-competition
   world-robot-summit/wrs-2025
   world-robot-summit/archives

資料
--------

.. toctree::
   :maxdepth: 1

   references/index
   update/index

:ref:`genindex` ・ :ref:`search` ・ `Choreonoid 開発版マニュアル <https://choreonoid.org/ja/manuals/latest/index.html>`__
