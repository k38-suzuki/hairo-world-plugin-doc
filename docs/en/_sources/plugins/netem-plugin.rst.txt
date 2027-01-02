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

Network interfaces of the NetemSimulator item
--------------------------------------------------------------------------------------------

.. list-table:: Network interfaces of the NetemSimulator item
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Interface
     - Dedicated test device. An interface with existing root or ingress traffic control cannot be used.
   * - IFB device
     - Virtual device for incoming traffic.

Destination address for the body and the network test
--------------------------------------------------------------------------------------------

.. list-table:: Destination address for the body and the network test
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Destination IP address
     - Set destinationIp or use the test dialog. A single IPv4 address is treated as /32. Use up to 15 targets with disjoint address ranges.

NEM Configuration dialog for the MultiCollider item
--------------------------------------------------------------------------------------------

Right-click the NEM MultiCollider item and choose NEM. Enter the values for that region in the NEM Configuration dialog.

.. list-table:: NEM Configuration dialog for the MultiCollider item
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Ingress Delay [ms]
     - Delay added to received traffic, 0–100000 ms.
   * - Egress Delay [ms]
     - Delay added to sent traffic, 0–100000 ms.
   * - Ingress Rate [kbit/s]
     - Limit in kbit/s, 0–11000000. Zero removes the limit.
   * - Egress Rate [kbit/s]
     - Limit in kbit/s, 0–11000000. Zero removes the limit.
   * - Ingress Loss [%]
     - Percentage of received packets discarded, 0–100%.
   * - Egress Loss [%]
     - Percentage of sent packets discarded, 0–100%.

Test controls in the Network Emulator dialog
--------------------------------------------------------------------------------------------

.. list-table:: Test controls in the Network Emulator dialog
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Start
     - Applies the test conditions to the device.
   * - Stop
     - Ends the test and removes the conditions.

Body-level destination address in the body file
--------------------------------------------------------------------------------------------

Add the following at the same level as name near the top of the copied Tank.body. Substitute the test peer address. Check that the project references this copy.

.. code-block:: yaml

   destinationIp: "192.168.11.101/32"

.. seealso::

   :doc:`/plugins/simple-collider-plugin`
