About HAIROWorld
===================================

The Japan Atomic Energy Agency (JAEA) developed HAIROWorld as part of its research on robots for decommissioning the Fukushima Daiichi Nuclear Power Station. The collection extends Choreonoid so that researchers can reproduce working conditions in a simulation.

What can you simulate?
-----------------------------------------------

Suppose a robot must inspect a valve behind a pipe. The robot may be able to reach the valve, yet an operator may have trouble stopping in front of it when the picture is noisy or delayed. Run the same route under different conditions and compare the points where the paths diverge.

.. list-table:: Choosing plugins for an experiment
   :header-rows: 1
   :widths: 32 68

   * - Task
     - Features
   * - Build a test site
     - Create stairs and pipes with :doc:`/plugins/body-generator-plugin` and place them with :doc:`/plugins/world-edit-plugin`.
   * - Move through water or air
     - Use :doc:`/plugins/cfd-plugin` for underwater thrusters and aircraft rotors.
   * - Change visibility
     - Mark a region with :doc:`/plugins/simple-collider-plugin` and apply camera effects with :doc:`/plugins/vfx-plugin`.
   * - Vary network conditions
     - Use :doc:`/plugins/netem-plugin` for delay and loss on an isolated test network.
   * - Compare paths
     - Record runs with :doc:`/plugins/motion-capture-plugin` and overlay them with :doc:`/plugins/motion-replay-plugin`.

Origin of the name
---------------------------------------

HAIRO is the Japanese word for decommissioning written in Roman letters. The name also recalls Hello World, a common first programming exercise. It expresses the hope that the software will help people begin exploring robotics and simulation for decommissioning.

This manual covers 19 main plugins and 13 sample plugins. Start with :doc:`/install/index`. For an aircraft, see :doc:`/simulation/drone-tutorial/index`.
