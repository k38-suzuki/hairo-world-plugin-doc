.. index:: WorldEdit, Place a model in a world

WorldEdit Plugin
================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------------------------------------------

Place models from Assets and edit their poses and controllers in Inspector. Requires the Body plugin.

Place a model in a world
------------------------------------------------------------------------------------------------

#. From the Choreonoid source directory run ``build/bin/choreonoid --world-edit sample/SimpleController/Tank.cnoid``.
#. Select World. Right-click the Assets tab, choose Add Folder and select a folder with body files.
#. Search by name under Models and drag a model onto the floor. Select the new body in the item tree and check Transform in Inspector.

.. figure:: images/WorldEdit.svg
   :align: center
   :alt: Assets Find model → Scene Drag onto floor → Inspector Check transform

   Place a model in a world

Assets tabs
------------------------------------------------------------------------------------------------

.. list-table:: Assets tabs
   :header-rows: 1
   :widths: 32 68

   * - Item
     - Description
   * - Models
     - Double-click a model to add it to the world.
   * - Controllers
     - Select one body and double-click a controller to attach it.
   * - Prefabs
     - Right-click a body and choose Save as Prefab to reuse it later.
   * - Worlds
     - Double-click a world template to open it.

.. seealso::

   :doc:`body-edit-plugin`
