.. index:: Netem, Simulating network delay and packet loss

Netem Plugin
===============

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Netem temporarily changes real Linux network settings when a robot enters a region.

Required plugins include Body, SimpleCollider.

Simulating network delay and packet loss
-------------------------------------------

This example uses **Tank.cnoid**. Save a copy of the project and duplicate the Tank model directory. The standard model has no destination address. Use the edited copy described below. Add NetemSimulator under AISTSimulator. For a separate test, right-click it and select Test.

.. warning::

   Use an isolated test network approved by the administrator. Changing a connection used for remote operation or administration can disconnect you.

#. Confirm the dedicated connection with the administrator. Prepare iproute2, Python 3 and polkit authentication. Have the administrator run ``sh misc/script/install-netem-helper.sh`` in the collection.
#. Set destinationIp on the test body to the peer IPv4 address and reload the body.
#. Select the interface and IFB device on the simulator. IFB is a virtual device for incoming traffic.
#. Create a MultiCollider of type NEM. Right-click it and set only the incoming delay to 100 ms.
#. Authenticate and start. Compare response times for the same traffic inside and outside the region. Stop and check that the previous settings have been restored.

.. figure:: images/NEM.png
   :align: center
   :alt: Separate settings for incoming and outgoing traffic

   Separate settings for incoming and outgoing traffic

.. list-table:: Network settings
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Interface
     - Dedicated test device. An interface with existing root or ingress traffic control cannot be used.
   * - IFB device
     - Virtual device for incoming traffic.
   * - Destination IP address
     - Set destinationIp or use the test dialog. A single IPv4 address is treated as /32. Use up to 15 targets with disjoint address ranges.
   * - Incoming delay
     - Delay added to received traffic, 0–100000 ms.
   * - Outgoing delay
     - Delay added to sent traffic, 0–100000 ms.
   * - Receive rate
     - Limit in kbit/s, 0–11000000. Zero removes the limit.
   * - Transmit rate
     - Limit in kbit/s, 0–11000000. Zero removes the limit.
   * - Incoming packet loss
     - Percentage of received packets discarded, 0–100%.
   * - Outgoing packet loss
     - Percentage of sent packets discarded, 0–100%.
   * - Start
     - Applies the test conditions to the device.
   * - Stop
     - Ends the test and removes the conditions.

Body file example
--------------------

Add the following at the same level as name near the top of the copied Tank.body. Substitute the test peer address. Check that the project references this copy.

.. code-block:: yaml

   destinationIp: "192.168.11.101/32"

Operating notes
------------------

If the authentication prompt is missing, check the helper and authentication agent. Region tests use the root link origin. Avoid overlapping destinations.

.. figure:: images/NetemSimulatorItem.png
   :align: center
   :alt: Interface selection depends on the local environment

   Interface selection depends on the local environment


.. seealso::

   :doc:`/plugins/simple-collider-plugin`
