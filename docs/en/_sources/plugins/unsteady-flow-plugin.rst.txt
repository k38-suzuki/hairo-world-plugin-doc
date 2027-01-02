.. index:: UnsteadyFlow, Changing flow periodically

UnsteadyFlow Plugin
======================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

This sample adds an oscillating force to steady flow in a fluid region. Use a vehicle with fluid resistance parameters.

Set ``BUILD_UNSTEADY_FLOW_SAMPLE=ON`` when building Choreonoid. Required plugins include Body, CFD.

Changing flow periodically
-----------------------------

Open the following underwater vehicle project.

.. code-block:: text

   sample/CFD/sample/BoxROV.cnoid

#. In BoxROV, check the CFD region in the item tree.
#. Set steady flow to ``0 0 0`` and enable the flow display.
#. Select Options - Unsteady Flow - Use an unsteady flow. Run from the initial state for at least three seconds.
#. Compare directions at 0.75 and 2.25 s. Stop, disable the option and repeat.

.. figure:: images/UnsteadyFlow-flow.svg
   :align: center
   :alt: One cycle of the additional force

   One cycle of the additional force

Unsteady Flow option and its effect on fluid regions
--------------------------------------------------------------------------------------------

.. list-table:: Unsteady Flow option and its effect on fluid regions
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Target
     - All checked MultiCollider items of type CFD.
   * - Period
     - One full cycle takes 3 seconds in this sample.
   * - Amplitude
     - Fixed at 2 N.
   * - Direction
     - Only the local X component changes. Rotating the region also rotates this direction.
   * - Steady flow
     - The oscillation is added to the constant force. A steady X component of 3 N gives a total of 1–5 N.

.. figure:: images/oscillation.svg
   :align: center
   :alt: Elapsed time and signed X force in newtons

   Elapsed time and signed X force in newtons

.. seealso::

   :doc:`/plugins/cfd-plugin`
