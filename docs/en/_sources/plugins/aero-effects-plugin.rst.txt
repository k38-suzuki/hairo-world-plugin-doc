.. index:: AeroEffects, Comparing rotor forces near a floor, wall or ceiling

AeroEffects Plugin
=====================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

A nearby surface changes the force on a rotor. Compare runs using the same aircraft, thrust and initial pose.

Set ``BUILD_AERO_EFFECTS_SAMPLES=ON`` when building Choreonoid. Required plugins include Body, CFD.

Comparing rotor forces near a floor, wall or ceiling
-------------------------------------------------------

The supplied aircraft and controller require ``BUILD_DJI_SAMPLE=ON`` (the default). Open the following rotorcraft project. Add an AeroEffectsSimulatorItem to the simulator that runs CFD if it is missing.

.. code-block:: text

   sample/AeroEffects/project/GroundEffect-05R.cnoid

#. Check that the floor lies below the rotors in GroundEffect-05R.
#. Turn off Ground effect, run briefly and record the height at a chosen time.
#. Restore the initial state, enable only Ground effect and compare the height at the same time.
#. Repeat with CeilingEffect-3R and WallEffect-3R for the ceiling and wall.

.. figure:: images/AeroEffects-flow.svg
   :align: center
   :alt: Comparing one surface effect at a time

   Comparing one surface effect at a time

AeroEffectsSimulatorItem properties
--------------------------------------------------------------------------------------------

Select AeroEffectsSimulatorItem under the simulator. Use the Property View to enable effects for each surface.

.. list-table:: AeroEffectsSimulatorItem properties
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Ceiling effect
     - Enables the effect near the ceiling. On by default.
   * - Wall effect
     - Enables the effect near a wall. On by default.
   * - Ground effect
     - Enables the effect near the ground. On by default.

Body-wide aerodynamic coefficients
--------------------------------------------------------------------------------------------

Put ``aero_effects`` alongside the top-level ``name`` in the body file. Set the coefficients under its ``ceiling``, ``wall`` and ``ground`` entries.

.. list-table:: Body-wide aerodynamic coefficients
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - aero_effects
     - Top-level body file entry with ceiling, wall and ground sections.
   * - force_coefficient
     - Scales the extra force near a surface in proportion to thrust.
   * - decay_coefficient
     - Controls how the effect decreases with distance measured in rotor radii. Use a nonnegative value. Larger values give faster decay.
   * - moment_coefficient
     - Scales the turning moment due to the wall.

Coefficients in the supplied model
-------------------------------------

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
   :alt: Distance from the rotor to the floor

   Distance from the rotor to the floor

.. seealso::

   :doc:`/plugins/cfd-plugin`, :doc:`/plugins/unsteady-flow-plugin`
