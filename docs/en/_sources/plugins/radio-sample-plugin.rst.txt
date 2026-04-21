.. index:: RadioSample, Radio quality, Repeater

RadioSample
==========================

This sample uses a simplified model of access point and repeater coverage to simulate radio quality and the connection path as a robot moves. The sample leaves the network settings and robot controls unchanged.

Set ``BUILD_RADIO_SAMPLE=ON`` when building Choreonoid. The sample requires Body and :doc:`simple-collider-plugin`.

Testing a connection through a repeater
------------------------------------------------

Open **Tank.cnoid** and place two coverage areas along the route.

#. Create a MultiCollider item under World. Choose Radio as its type and set Role to Access Point. Set the collider type to Sphere and the radius to 2 m. Set the center to the initial position of Tank, ``-2 -0.5 0.106``.
#. Create a second Radio item and set Role to Repeater. Select Sphere again, use the same radius and set the center to ``-0.5 -0.5 0.106``.
#. Expand Simulators and add RadioSimulatorItem under AISTSimulator. Enter ``Tank`` in Target body and enable Show connections.
#. Select AISTSimulator, start the simulation and drive Tank in the positive X direction. Watch Radio quality and the path in the Scene View. Beyond the access point’s range, the path goes through the repeater while Tank remains in its coverage area.

Use exactly one access point per world. Obstacles and relaying reduce the quality score. The display reads Disconnected when no route is available.
