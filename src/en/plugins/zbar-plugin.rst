.. index:: ZBar, Reading a QR code from an image

ZBar Plugin
==============

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Read a code in the current camera frame and display the decoded text in the Message View.

Set ``BUILD_ZBAR_PLUGIN=ON`` when building Choreonoid. Required plugins include Body.

Reading a QR code from an image
----------------------------------

This example uses **Tank.cnoid**. Install zbarimg on a UNIX-like system. For Kinect, add a GL Vision Simulator under AISTSimulator. Place an object bearing a QR code in front of the camera. The standard lab has no test code. Enable Options - ZBar - Show QR reader button.

#. Open the Image View and select the camera on its toolbar.
#. Move the camera until all four corners of the code are visible.
#. Click Read QR on the image toolbar and check the text in the Message View.

.. figure:: images/ZBar-flow.svg
   :align: center
   :alt: Reading the selected image

   Reading the selected image

.. list-table:: QR reader controls
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Button visibility
     - Hidden initially. Toggle it in Options.
   * - Source
     - The item selected on the image toolbar supplies the frame independently of the Scene View.
   * - Read QR
     - Saves one frame as a temporary PNG and passes it to zbarimg.

Operating notes
------------------

The action requires an image. Check that it is visible and that zbarimg is available. For blur, reflections or mosaic effects, adjust the field of view, lighting or image effects.


.. seealso::

   :doc:`/plugins/vfx-plugin`, :doc:`/plugins/device-tuner-plugin`
