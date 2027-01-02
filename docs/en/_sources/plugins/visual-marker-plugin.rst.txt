.. index:: VisualMarker, ArUcoMarker, QRMarker, QR code

VisualMarker Plugin
============================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------

Display a QR code or an ArUco marker on a body link and change its contents during simulation. A controller can also generate a QR code image or read text from a camera image.

The Body plugin is required. On Ubuntu, run ``./install-opencv-dev.sh`` in the plugin collection's ``misc/script/`` directory. Set ``BUILD_VISUAL_MARKER_PLUGIN=ON`` when building Choreonoid.

Displaying a QR code on a body
------------------------------------------------------------------------------------------------

#. Copy a body file and add the device shown below to the link’s ``elements`` list.
#. Load the copy, check the body in the item tree and look at the front of the marker.
#. Change ``text`` to ``Valve_B`` and reload the file. Check that the pattern changes.

.. figure:: images/QRMarker.png
   :align: center
   :width: 280px
   :alt: Front of the panel displaying the QR code for Valve_A

   Panel displaying Valve_A

QRMarker device settings
------------------------------------------------------------

In the body file (``.body``), add the following entry to the ``elements`` of the desired link under ``links``. The display lies in the device's XY plane and faces the positive Z direction.

.. code-block:: yaml

   -
     type: QRMarker
     name: QR1
     translation: [ 0, -0.021, 0.35 ]
     rotation: [ 1, 0, 0, 90 ]
     size: 0.4
     text: "Valve_A"
     max_text_bytes: 32
     on: true

.. list-table:: QRMarker device display settings
   :header-rows: 1

   * - Field
     - Meaning
     - Default
   * - ``size``
     - Side length of the square in metres, including the margin. Use a positive value.
     - 0.2
   * - ``text``
     - UTF-8 text to encode.
     - Empty string
   * - ``max_text_bytes``
     - Maximum text length in bytes. Specify an integer from 1 to 2331 at level M.
     - 256
   * - ``on``
     - Set to true to turn the display on or false to turn it off.
     - true

Generating and reading QR codes in a controller
------------------------------------------------------------

Link the controller to ``CnoidVisualMarkerPlugin``. In this example, reading the generated image sets ``text`` to ``Valve_A``.

.. code-block:: cpp

   #include <cnoid/QRCode>

   auto image = cnoid::generateQRCode("Valve_A");
   auto text = cnoid::readQRCode(image);

To read camera images, call ``io->enableInput(camera)`` during initialization and ``cnoid::readQRCode(camera->image())`` in the control loop. If several codes are decoded, the function returns the first string.

To change the panel, include ``<cnoid/QRMarker>`` and call ``setText()`` on the QRMarker device to set the text and ``on()`` to switch the display on or off. Call ``notifyStateChange()`` after making the changes.

Error correction and ArUcoMarker settings
------------------------------------------------------------------------------------------------

Set ``error_correction_level`` to L, M (default), Q or H. The respective byte limits are 2953, 2331, 1663 and 1273. Keep ``max_text_bytes`` within the selected limit.

For an ArUco marker, use ``type: ArUcoMarker`` and replace the text fields with ``dictionary`` and ``marker_id``. The defaults are ``DICT_4X4_50`` and 0. This dictionary accepts IDs 0–49. The marker starts on with a side length of 0.2 m.

Open Tools - Marker Randomizer, choose the world and output directory and click Generate. By default the tool generates eight uppercase letters or digits per QR code and assigns ArUco IDs. Check the mapping in the CSV file. Automatic generation at simulation start is off by default.
