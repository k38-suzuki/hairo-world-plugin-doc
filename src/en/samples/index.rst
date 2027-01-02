Samples
==================================================

This chapter covers the examples in the ``sample`` directory. Before building Choreonoid, enable the CMake options for the examples you want to try.

.. toctree::
   :maxdepth: 2

   /plugins/analog-meter-plugin
   /plugins/gnss-plugin
   /plugins/interval-timer-plugin
   /plugins/device-tuner-plugin
   /plugins/aero-effects-plugin
   /plugins/lift-sample-plugin
   /plugins/unsteady-flow-plugin
   /plugins/joint-planner-plugin
   /plugins/frechet-distance-plugin
   /plugins/radio-sample-plugin
   /plugins/phits-plugin
   /plugins/ally-plugin
   /plugins/openxr-plugin
   /plugins/icon-preview-plugin
   /plugins/s3-client-plugin
   /plugins/s3-sample1-plugin

Robot and environment samples
------------------------------------------------------------

Check the sample build options in :doc:`/install/index` and enable the ones for your robot before building. Paths below are relative to the collection’s ``sample/`` directory. Connect a gamepad, open a project and start the simulation.

* **Boston Dynamics** — Open ``Spot.cnoid`` or ``SpotArm.cnoid`` in ``BostonDynamics/sample/``. In walking mode, move with the left stick and turn by moving the right stick left or right.
* **Kinova Robotics** — Open ``Gen2.cnoid``, ``Gen3.cnoid`` or ``Gen3lite.cnoid`` in ``KinovaRobotics/sample/``. Use the sticks and directional pad to move and rotate the wrist. Use A and B to open and close the gripper.
* **DJI** — ``DJI/sample/SimpleTello.cnoid`` uses ``TelloJoystickController``.
* **CFD** — Try underwater operation in ``CFD/sample/BoxROV.cnoid`` or flight in ``CFD/sample/HobbyDrone.cnoid``. The HobbyDrone camera requires :doc:`/plugins/vfx-plugin`.

Load robot models from ``ClearpathRobotics/model/`` and environment models such as stairs and a test pool from ``NARREC/model/``.
