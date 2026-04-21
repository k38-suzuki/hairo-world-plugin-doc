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

#. Locate the CFD simulator under AISTSimulator and the CFD MultiCollider under World. Add either item if needed.
#. Right-click the region and choose CFD. Note the density and viscosity. Set all three steady flow components to zero.
#. Run with the vehicle inside the region and stop. Increase only the first component and run from the same initial pose.
#. Compare directions of travel. Enable the flow display and rotate the region to see how the direction changes.

.. figure:: images/CFD.png
   :align: center
   :alt: Fluid properties for a single region

   Fluid properties for a single region

.. list-table:: Fluid settings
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
     - Toggles the flow display in the properties.
   * - Reset
     - Restores the dialog values.
   * - OK
     - Applies changes and closes the dialog.

Item hierarchy
-----------------

.. code-block:: text

   World
   ├─ BoxROV
   │  └─ Controller
   ├─ Water (MultiCollider)
   └─ AISTSimulator
      └─ CFDSimulator

Vehicle settings
-------------------

.. list-table:: Body file entries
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

In the link’s ``elements`` list, use :ref:`Thruster <device-thruster>` or :ref:`Rotor <device-rotor>` for propulsion and :ref:`BatteryDevice <device-batterydevice>` for the battery.

.. note::

   Compare the density of the surrounding fluid with the density of the link when checking buoyancy.

Using the supplied controller
--------------------------------

Move the left stick vertically for equal thrust or horizontally for differential steering. Axis values below 0.2 in absolute value are neutral. Check that both LeftThruster and RightThruster exist.

Reading remaining charge
---------------------------

A current of 2000 mA for 180 seconds consumes 2000 × 180 / 3600 = 100 mAh. Charge stays between zero and the maximum capacity. Identify the battery and propulsion devices by their model names.

Operating notes
------------------

The link origin must lie inside the region even when the visible surface touches water. In an overlap, the first match in reverse search order applies. Check density, device power and the controller if there is no thrust.


.. seealso::

   :doc:`/plugins/simple-collider-plugin`, :doc:`/plugins/aero-effects-plugin`, :doc:`/plugins/unsteady-flow-plugin`, :doc:`/plugins/lift-sample-plugin`

For an aircraft example, see :doc:`/simulation/drone-tutorial/index`.
