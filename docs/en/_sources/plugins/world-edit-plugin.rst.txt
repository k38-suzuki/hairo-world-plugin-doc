.. index:: WorldEdit, Moving a body in fixed increments

WorldEdit Plugin
===================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Translate or rotate a model, such as a robot or floor, by a fixed step in world or body coordinates.

Required plugins include Body.

Moving a body in fixed increments
------------------------------------

This example uses **Tank.cnoid**. Tank starts at (−2, −0.5, 0.106) m facing positive world X. Move it forward 10 cm and turn left 90 degrees. Open View - Show View - Body Location.

#. Stop the simulation and select only Tank in the item tree.
#. Set Coordinate System to World and Translation Step to 0.1. Press X+ once. X changes from −2 to −1.9 m.
#. Set Rotation Step to 90 and press Y+ in the rotation row.
#. Switch to Body and press X+ in the translation row. The world Y coordinate now changes from −0.5 to −0.4 m.

.. figure:: images/BodyLocationView.png
   :align: center
   :alt: Translation controls above the rotation controls

   Translation controls above the rotation controls

.. list-table:: Coordinate system and step sizes
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - World
     - Uses axes fixed to the ground.
   * - Body
     - Uses the orientation of each body. Bodies facing different directions move in different directions.
   * - Translation Step [m]
     - Distance per click along the positive or negative X, Y or Z axis.
   * - Rotation Step [deg]
     - Angle per click about X for roll, Y for pitch or Z for yaw.

.. list-table:: Body Location buttons
   :header-rows: 1
   :widths: 31 69

   * - Button
     - Action
   * - X+ / X−
     - Translate along X in the selected frame.
   * - Y+ / Y− (translation)
     - Translate along Y.
   * - Z+ / Z−
     - Translate along Z. In world coordinates this moves the body up or down.
   * - R+ / R−
     - Roll about X.
   * - P+ / P−
     - Pitch about Y.
   * - Y+ / Y− (rotation)
     - Yaw about Z.

.. figure:: images/axes.svg
   :align: center
   :alt: A vehicle facing positive world Y. Orange arrows show the direction of motion.

   A vehicle facing positive world Y. Orange arrows show the direction of motion.

.. note::

   The default translation is 1 m and rotation is 10 degrees. Both accept 0–9999. Locked bodies stay in place. A successful move also updates the initial state.

Registering a body in the library
------------------------------------------------------------

Register frequently used bodies so you can select them by thumbnail and load them into other projects.

#. Open View - Show View - Body Library.
#. Click the + button to the right of the Standard tab and select an empty folder or an existing library folder containing ``index.yaml``.
#. In the item tree, right-click a body loaded from a ``.body`` file and choose Register in Body Library. Choreonoid generates a thumbnail automatically.
#. Double-click the body in the library. Use Body Location to adjust its position and orientation.

To register several bodies at once, right-click the new tab, choose Register Folder... and select the folder containing the body files. Use separate folders for the source models and the library. Neither folder should contain the other.

To rename the tab, right-click it and choose **Rename Tab...**. The project stores the tab configuration. To use the same library in another project, click + and open the library folder.

The library references the original body file. Keep that file in place after registration.

Operating notes
------------------

Both rows contain Y buttons. Use the translation row for sideways motion. If multiple bodies move unintentionally, select only one body.


.. seealso::

   :doc:`/plugins/body-generator-plugin`, :doc:`/plugins/tpv-camera-plugin`
