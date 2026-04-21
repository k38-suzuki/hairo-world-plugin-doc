.. index:: OpenXR, Viewing a scene with a virtual or physical headset

OpenXR Plugin
================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Test the rendering environment with a virtual headset before connecting hardware.

Set ``BUILD_OPEN_XR_PLUGIN=ON`` when building Choreonoid.

Viewing a scene with a virtual or physical headset
-----------------------------------------------------

This example uses **Tank.cnoid**. On Linux, prepare X11, GLX, OpenGL and OpenXR. Open Tools - VR Launcher.

#. Show Tank and the floor in the Scene View.
#. Select Virtual headset and press Start. The button changes to Stop during operation.
#. Stop the virtual session. Prepare the OpenXR runtime for your headset.
#. Select Physical headset and start again. Press Stop to disconnect when finished.

.. figure:: images/OpenXR-flow.svg
   :align: center
   :alt: Sending a stereo view to a headset

   Sending a stereo view to a headset

.. list-table:: Launch settings
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Launch mode
     - Choose virtual or physical. The selection persists between sessions.
   * - Virtual headset
     - Uses Monado. Check monado-service and libopenxr1-monado.
   * - Physical headset
     - Requires a compatible runtime and stereo rendering.
   * - Graphics environment
     - Use Qt xcb, direct GLX rendering and OpenGL 3.3 or later. Meet any additional runtime requirements.

Operating notes
------------------

Show the Scene View first if no camera is available. Check the launch environment for X11 errors. For virtual startup failures, inspect the Monado service and configuration.


.. seealso::

   :doc:`/plugins/system-ui-plugin`, :doc:`/plugins/tpv-camera-plugin`
