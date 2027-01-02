.. index:: PyTorch, Running a trained policy

PyTorch Plugin
=================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

The plugin passes the robot state to a trained model and returns control values. The supplied SpotRL project demonstrates this process.

Set ``BUILD_PYTORCH_SAMPLE=ON`` when building Choreonoid.

Running a trained policy
---------------------------

Build with PYTORCH_DIR pointing to LibTorch. The controller uses the plugin without a separate view.

.. code-block:: text

   sample/PyTorch/project/SpotRL.cnoid

#. Use a trusted model. Check that the Spot model and SpotPolicyController are installed.
#. Open SpotRL.cnoid and inspect the controller options under the robot.
#. Run and check the Message View for model loading errors or an unexpected number of inputs.

.. figure:: images/PyTorch-flow.svg
   :align: center
   :alt: From observations to control output

   From observations to control output

Model file, inputs and outputs of SpotPolicyController
--------------------------------------------------------------------------------------------

.. list-table:: Model file, inputs and outputs of SpotPolicyController
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Model file
     - SpotRL defaults to spot_policy.pt under SpotRL/policy in the share directory. Override the file name with the first controller argument.
   * - Calculation interval
     - 0.02 s in the supplied Spot controller.
   * - Input
     - CPU float32 array of shape [1, input count]. The controller determines the order and number of observations.
   * - Output
     - CPU float32 vector or single-row array. Check the element count and that all values are finite.

.. seealso::

   :doc:`/plugins/resource-monitor-plugin`
