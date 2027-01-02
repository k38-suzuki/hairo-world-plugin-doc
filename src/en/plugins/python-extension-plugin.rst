.. index:: PythonExtension, Drive Tank with Python

PythonExtension Plugin
================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------------------------------------------

Control a robot from a Python script. Requires Body, Python and WorldEdit. Use these build settings.

.. code-block:: text

   ENABLE_PYTHON=ON
   CHOREONOID_PYTHON_BINDING_BACKEND=nanobind
   BUILD_PYTHON_EXTENSION_PLUGIN=ON

Drive Tank with Python
------------------------------------------------------------------------------------------------

#. Connect a gamepad and open ``sample/PythonController/project/PythonTank.cnoid`` in the collection.
#. Select the Python controller item under Tank and check that Script points to ``TankJoystickController.py``.
#. Select AISTSimulator and start the simulation. Drive with the left stick and aim the turret with the right stick.

.. figure:: images/PythonExtension.svg
   :align: center
   :alt: PythonTank.cnoid Tank → Controller initialize(io) → control() TankJoystickController.py

   Drive Tank with Python

Controller class methods
------------------------------------------------------------------------------------------------

.. list-table:: Controller class methods
   :header-rows: 1
   :widths: 32 68

   * - Item
     - Description
   * - ``initialize(self, io)``
     - Get the body and joints, enable input and output, and return True on success.
   * - ``control(self)``
     - Update targets on each control cycle and return True to continue.
