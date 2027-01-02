.. index:: BodyEdit, Creating terrain, pipes and tracked robots

BodyEdit Plugin
=======================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

The Body Generator creates body files from dimensions. A staircase makes it easy to compare the numbers you enter with the resulting scene.

Required plugins include Body.

Creating terrain, pipes and tracked robots
---------------------------------------------

This example uses **Tank.cnoid**. Open Tools - Body Generator. Use the list on the left to select a shape. Add the resulting staircase to the same World as Tank to compare their sizes.

#. Select Stairs and click New to restore the defaults.
#. Set the tread to 0.30 m, riser to 0.15 m and number of steps to 4. The total rise is 0.60 m.
#. Choose Save As and save stairs.body in a writable directory.
#. Select World, load the saved body and check the item. Look at the steps from the side.

.. figure:: images/gen3.png
   :align: center
   :alt: Stair dimensions and step count

   Stair dimensions and step count

File commands and staircase settings in the Body Generator dialog
--------------------------------------------------------------------------------------------

.. list-table:: File commands and staircase settings in the Body Generator dialog
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - New
     - Restores the default parameters.
   * - Save
     - Overwrites the current output file.
   * - Save As
     - Lets you choose a file name and location.
   * - Mass
     - Body mass in kilograms.
   * - Color
     - Click the button to choose a display color.
   * - Tread
     - Depth of one step in the direction of travel.
   * - Stair width
     - Distance from one side to the other.
   * - Riser
     - Vertical distance between adjacent treads.
   * - Stringer width
     - Width of each board supporting the treads at the sides.
   * - Tread thickness
     - Thickness of the board on which the robot stands.
   * - Number of steps
     - Enter 1 to 9999.

Straight and bent pipe dimensions in Body Generator
--------------------------------------------------------------------------------------------

.. figure:: images/gen0.png
   :align: center
   :alt: Enter the inner and outer diameters of the pipe

   Enter the inner and outer diameters of the pipe

.. list-table:: Pipe dimensions in the Body Generator dialog
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Inner diameter
     - Diameter of the bore. Set it below the outer diameter.
   * - Outer diameter
     - Total diameter. Half the difference between diameters gives the wall thickness.
   * - Length
     - Distance along the pipe axis.
   * - Opening angle
     - Angular extent of the cutout in the side.
   * - Inner and outer step angles
     - Angular spacing of faces in a cross section. Smaller values produce a rounder surface with more faces.
   * - Advanced settings
     - For a square pipe, specify width, height, radius and length. Width and height are linked.
   * - Bend radius
     - Radius of the arc followed by the pipe.
   * - Bend angle
     - Change in direction. Use 90 degrees for a right angle.
   * - Bend step angle
     - Angular spacing along the bend.
   * - Step angle
     - Angular spacing around a cross section.

.. figure:: images/gen1.png
   :align: center
   :alt: Bend radius and pipe diameter are independent

   Bend radius and pipe diameter are independent

Terrain shapes in Body Generator
--------------------------------------------------------------------------------------------

.. figure:: images/gen2.png
   :align: center
   :alt: Slope width, height and length

   Slope width, height and length

.. list-table:: Terrain parameters in the Body Generator dialog
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Slope width
     - Distance across the slope.
   * - Slope height
     - Height at the upper end.
   * - Slope length
     - Distance along the travel direction. Increasing length at a fixed height makes the slope gentler.
   * - Grating height
     - Height of the bars.
   * - Frame width
     - Horizontal dimension of the outer frame member.
   * - Frame depth
     - Vertical dimension of the outer frame member in plan view.
   * - Cell width
     - Horizontal dimension of one cell.
   * - Cell depth
     - Vertical dimension of one cell in plan view.
   * - Horizontal cell count
     - Number of cells per row.
   * - Vertical cell count
     - Number of cells per column.
   * - CSV file
     - Enter one height at each grid location. Omit headers and use the same column count in each row. Negative heights become zero.
   * - Scale
     - Multiplier from 0.1 to 10. At the default of 1, spacing is 0.1 m and a value of 2 gives a height of 0.2 m.

.. figure:: images/gen4.png
   :align: center
   :alt: Grating frame and cells

   Grating frame and cells

.. figure:: images/gen5.png
   :align: center
   :alt: CSV input for box terrain

   CSV input for box terrain

.. code-block:: text

   0,0,0,0
   0,1,2,0
   0,0,0,0

Chassis and track settings in Body Generator
--------------------------------------------------------------------------------------------

.. figure:: images/gen6.png
   :align: center
   :alt: Chassis and left and right track settings

   Chassis and left and right track settings

.. list-table:: Chassis and tracks in the Body Generator dialog
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Chassis mass
     - Mass of the main body.
   * - Chassis color
     - Display color of the body.
   * - Chassis dimensions
     - Lengths along X, Y and Z.
   * - Track mass
     - Mass of the track assembly.
   * - Track color
     - Display color of the track.
   * - Radius
     - Wheel radius.
   * - Width
     - Track width.
   * - Wheelbase
     - Distance between front and rear wheel centers.
   * - Subtrack radii
     - Wheel radii at the front and rear ends of the auxiliary track.
   * - Subtrack width
     - Width of the auxiliary track.
   * - Subtrack wheelbase
     - Distance between the two wheel centers of the auxiliary track.
   * - Spacer dimensions
     - Size of the part between the main and auxiliary tracks.
   * - Enable AGX
     - Uses AGX belts with a compatible simulator.
   * - Number of nodes
     - Number of elements making up the belt.
   * - Node width
     - Width of each element.
   * - Recess thickness
     - Thickness of the thinner part of the belt.
   * - Projection thickness
     - Thickness including the raised tread.
   * - Projection interval
     - Number of elements between raised treads.
   * - Tension
     - Adjusts belt tension.
   * - Hinge friction
     - Resistance to rotation between adjacent elements.
   * - Normal force
     - Force used to calculate friction.
   * - Compliance
     - How readily a part deforms under load.
   * - Damping
     - How quickly oscillations subside.
   * - Merge threshold
     - Condition for treating the track and wheel as a unit.
   * - Split threshold
     - Condition for separating merged parts.
   * - Import
     - Reads generator settings from YAML. Builds without AGX support ignore the Enable AGX setting.
   * - Export
     - Saves the generator settings to YAML, including AGX track settings such as node thickness and width. Save the body file separately.

Calculating inertia in the Link inertia dialog
--------------------------------------------------------------------------------------------

.. figure:: images/inertia.png
   :align: center
   :alt: Mass properties calculated from collision geometry

   Mass properties calculated from collision geometry

#. Right-click the body in the item tree and choose Calculate inertia.
#. Select a link and enter a positive mass. Check each collision shape and dimension. Add material and subtract cavities.
#. Click Calculate to inspect volume, density, center of mass and inertia tensor. Use Copy to retrieve the result.

Choosing a body file version in the Convert Format dialog
--------------------------------------------------------------------------------------------

Select a body loaded from a body or YAML file and choose Filters - Convert body file format. Check the targets and destination version, 1.0 or 2.0. Leave overwrite off for the first conversion. The Message View reports converted, unchanged and failed files. Use a single UTF-8 document. Inspect the original for duplicate keys or entries the destination format cannot retain.

Choosing dimensions
----------------------

.. list-table:: Defaults and accepted ranges
   :header-rows: 1
   :widths: 28 32 40

   * - Parameter
     - Default
     - Range
   * - Straight pipe length
     - 1 m
     - 0.01–1000 m
   * - Straight pipe inner diameter
     - 0.03 m
     - 0.01–1000 m
   * - Straight pipe outer diameter
     - 0.05 m
     - 0.01–1000 m
   * - Opening angle
     - 0 degrees
     - 0–359 degrees
   * - Bend radius
     - 0.5 m
     - 0.01–1000 m
   * - Bend angle
     - 90 degrees
     - 1–360 degrees
   * - Inner step angle
     - 30 degrees
     - 1–120 degrees
   * - Outer step angle
     - 30 degrees
     - 1–120 degrees
   * - Bend step angle
     - 30 degrees
     - 1–120 degrees
   * - Bent pipe cross-section step
     - 30 degrees
     - 1–120 degrees
   * - Slope width
     - 1 m
     - 0.001–1000 m
   * - Slope height
     - 1 m
     - 0.001–1000 m
   * - Slope length
     - 1 m
     - 0.001–1000 m
   * - Stair tread
     - 0.15 m
     - 0.001–1000 m
   * - Stair width
     - 0.75 m
     - 0.001–1000 m
   * - Riser
     - 0.23 m
     - 0.001–1000 m
   * - Number of steps
     - 10
     - 1–9999
   * - Horizontal cell count
     - 50
     - 0–1000
   * - Vertical cell count
     - 5
     - 0–1000

.. note::

   The inertia tool uses box, sphere and cylinder collision shapes. A link with only visual geometry cannot be calculated. When preserving the original, converting robot.body to version 2 produces robotv2.body.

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

Coordinate system and step sizes in the Body Location view
--------------------------------------------------------------------------------------------

.. list-table:: Coordinate system and step sizes in the Body Location view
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

.. seealso::

   :doc:`/plugins/world-edit-plugin`, :doc:`/plugins/motion-log-plugin`
