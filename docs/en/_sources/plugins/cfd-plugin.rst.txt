.. index:: CFD, Setting fluid forces in water and air

CFD Plugin
=============

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

CFD computes forces on links from the fluid in each region. Use it to examine buoyancy, drag and propulsion.

Required plugins include Body, SimpleCollider.

Setting fluid forces in water and air
----------------------------------------

BoxROV includes the parameters needed for buoyancy and drag. Open the following project.

.. code-block:: text

   sample/CFD/sample/BoxROV.cnoid

#. Locate CFDSimulator under AISTSimulator and CFDCollider under World. The former runs the simulation and the latter defines the water region.
#. Right-click the region and choose CFD. Note the density and viscosity. Set all three steady flow components to zero.
#. Run with the vehicle inside the region and stop. Increase only the first component and run from the same initial pose.
#. Compare directions of travel. Enable the flow display and rotate the region to see how the direction changes.

.. figure:: images/CFD.png
   :align: center
   :alt: Fluid properties for a single region

   Fluid properties for a single region

Fluid properties of the MultiCollider item
--------------------------------------------------------------------------------------------

Select CFDCollider in the item tree. In the Property View, set the surrounding fluid density, viscosity, steady flow and flow visibility. You can also right-click the item and choose CFD to edit the first three values. Reset and OK are buttons in this dialog.

.. list-table:: CFD MultiCollider item properties
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Density [kg/m^3]
     - Range 0–9999. Below 500, rotors provide thrust. At 500 or above, thrusters provide thrust. Try 1.2 for air or 1000 for water.
   * - Viscosity [Pa*s]
     - Sets viscous resistance. Range 0–9999.
   * - Steady flow [N, N, N]
     - Force along the local X, Y and Z axes. Enter newtons here, not velocity in m/s.
   * - Show flow
     - Shows a red arrow for the combined steady and unsteady force. Off by default.
   * - Variable arrow length
     - Makes arrow length proportional to force. Off by default, with a fixed length of 0.4 m.
   * - Arrow scale
     - Positive scale for variable length. The default of 0.01 m/N gives a 0.1 m arrow for 10 N.

Buttons in the CFD Configuration dialog
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: CFD Configuration dialog buttons
   :header-rows: 1
   :widths: 31 69

   * - Button
     - Action
   * - Reset
     - Sets density, viscosity and all steady flow components in the dialog to zero.
   * - OK
     - Applies changes and closes the dialog.

CFD simulator and fluid region in the item tree
----------------------------------------------------------------

.. code-block:: text

   World
   ├─ BoxROV
   │  └─ Controller
   ├─ CFDCollider (water region)
   └─ AISTSimulator
      └─ CFDSimulator

Link settings in the body file for buoyancy and drag
--------------------------------------------------------------------------------------------

In the body file’s ``links`` list, add these fields alongside ``mass`` on each affected link. Here ``density`` is the mean density of that link in kg/m³. Buoyancy is calculated when both the link density and the surrounding fluid density set on the MultiCollider item are positive.

.. list-table:: Buoyancy and drag fields for each link
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - density
     - Positive mean link density. Mass divided by density gives the volume used for buoyancy.
   * - center_of_buoyancy
     - Point where buoyancy acts, expressed in link coordinates. An offset from the center of mass can rotate the link.
   * - drag_coefficient
     - Scales resistance due to speed and projected area in the direction of travel.
   * - viscous_drag_coefficient
     - Viscous resistance to translation.
   * - viscous_torque_coefficient
     - Viscous resistance to rotation.

Propulsion and battery device settings in the body file
--------------------------------------------------------------------------------------------

In the link’s ``elements`` list, use :ref:`Thruster <device-thruster>` or :ref:`Rotor <device-rotor>` for propulsion and :ref:`BatteryDevice <device-batterydevice>` for the battery.

.. _device-common-fields:

Device identification and mounting settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Load the plugin that provides the device before opening the body file. Add one node per device to the ``elements`` list of the link that carries it.

.. list-table:: Device identification and placement
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - Device type. Use the exact capitalization of the device type.
   * - ``name``
     - Device name. If the controller looks up a device by name, use the name it expects.
   * - ``id``
     - Integer identifying a device among devices of the same type.
   * - ``translation``
     - Mounting position in metres, given as ``[ x, y, z ]`` in the parent frame. Defaults to the parent origin.
   * - ``rotation``
     - Orientation relative to the parent, given as ``[ x, y, z, angle ]``. The first three values specify the rotation axis. Format 2.0 uses degrees. By default the device faces the same way as its parent.

.. index:: Thruster

.. _device-thruster:

Thruster device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defines an underwater thruster. Positive thrust acts along the local positive X axis. Thrust applies when the link origin is inside a fluid region with a density of at least 500 kg/m³.

.. list-table:: Thruster device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``Thruster``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``symbol``
     - Shows a green arrow along the local X axis when the device is on. Defaults to ``true``.
   * - ``variable_arrow_length``
     - Defaults to ``false`` (fixed length of 0.1 m). With ``true``, the arrow scales with thrust, reverses for negative thrust and disappears at zero.
   * - ``arrow_scale``
     - Positive scale for variable length, applied to the magnitude of thrust after limiting and adding the offset. Defaults to 0.01 m/N.
   * - ``thrust_range``
     - Thrust limits in newtons, given as ``[ minimum, maximum ]``. By default thrust can act in either direction.
   * - ``thrust_offset``
     - Thrust added after limiting the command to the specified range. Defaults to 0 N.
   * - ``torque_offset``
     - Offset added to the torque about the thrust axis. Defaults to 0 N·m.

.. index:: Rotor

.. _device-rotor:

Rotor device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defines a rotor for flight. Positive thrust acts along the local positive Z axis. Thrust applies when the link origin is inside a fluid region with a density of below 500 kg/m³.

.. list-table:: Rotor device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``Rotor``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``symbol``
     - Shows a blue arrow along the local Z axis when the device is on. Defaults to ``true``.
   * - ``variable_arrow_length``
     - Defaults to ``false`` (fixed length of 0.1 m). With ``true``, the arrow scales with thrust, reverses for negative thrust and disappears at zero.
   * - ``arrow_scale``
     - Positive scale for variable length, applied to the magnitude of thrust after limiting and adding the offset. Defaults to 0.01 m/N.
   * - ``thrust_range``
     - Thrust limits in newtons, given as ``[ minimum, maximum ]``. The default minimum is 0 with no practical upper limit.
   * - ``thrust_offset``
     - Thrust added after limiting the command to the specified range. Defaults to 0 N.
   * - ``torque_offset``
     - Offset added to the torque about the thrust axis. Defaults to 0 N·m.

This example sets the density of the CHASSIS link and the thrust range of its Rotor device. If the link already has an ``elements`` list, append the rotor to that list.

.. code-block:: yaml

   links:
     -
       name: CHASSIS
       density: 850.0
       elements:
         -
           type: Rotor
           name: Rotor_FR
           translation: [ 0.04, -0.045, 0.015 ]
           thrust_range: [ 0, 2 ]
           symbol: false

Here the rotor accepts thrust commands from 0 to 2 N. Use a controller to supply the command.

.. index:: BatteryDevice

.. _device-batterydevice:

BatteryDevice device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Tracks remaining charge from current and elapsed time.

.. list-table:: BatteryDevice device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``BatteryDevice``
   * - ``max_capacity``
     - Full charge in mAh. Use a positive finite value. The default imposes no practical limit.
   * - ``current``
     - Current in milliamperes. Positive values discharge the battery and negative values charge it. Defaults to 0 mA.

For example, with ``max_capacity`` set to 1000 mAh and ``current`` to 2000 mA, the charge consumed in 180 seconds is 2000 × 180 / 3600 = 100 mAh. A fully charged battery then has 900 mAh remaining. Charge stays between zero and the maximum capacity. Use the device names in the model to identify the battery and propulsion devices when reading their states.

Using the supplied controller
--------------------------------

Move the left stick vertically for equal thrust or horizontally for differential steering. Axis values below 0.2 in absolute value are neutral. Check that both LeftThruster and RightThruster exist.

.. seealso::

   :doc:`/plugins/simple-collider-plugin`, :doc:`/plugins/aero-effects-plugin`, :doc:`/plugins/unsteady-flow-plugin`, :doc:`/plugins/lift-sample-plugin`

For an aircraft example, see :doc:`/simulation/drone-tutorial/index`.
