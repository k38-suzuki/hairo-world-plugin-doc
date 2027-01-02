.. index:: DeviceTuner, Adjusting cameras and lights

DeviceTuner Plugin
=====================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Change the field of view and illumination while the model is open.

Set ``BUILD_DEVICE_TUNER_SAMPLE=ON`` when building Choreonoid. Required plugins include Body.

Adjusting cameras and lights
-------------------------------

This example uses **Tank.cnoid**. Tank carries Kinect, Theta and a light named Light. Add a GL Vision Simulator under AISTSimulator to generate images.

#. Stop the simulation. Right-click Tank, choose Device Tuner and select Kinect.
#. Enable the camera. Change the field of view and compare images from the same pose.
#. Select Light. Change the color, intensity and attenuation separately.
#. With the simulation stopped, click Restore original to compare with the initial settings.

.. figure:: images/tunerchoices.png
   :align: center
   :alt: Device Tuner in the body context menu

   Device Tuner in the body context menu

Camera and light settings in the Device Tuner dialog
--------------------------------------------------------------------------------------------

.. list-table:: Switching devices on and off in the Device Tuner dialog
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Enabled
     - Switches the device on or off. Also available for range sensors.

Light device color, intensity and direction
--------------------------------------------------------------------------------------------

Select a point light or spotlight in the Device Tuner dialog. Direction, beam width, cutoff angle and exponent appear only for spotlights.

.. list-table:: Light device color, intensity and direction
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Red, green, blue
     - Light color. Each component ranges from 0 to 1. Use 1 for all three to obtain white.
   * - Intensity
     - Light output, from 0 to 1000000.
   * - Constant attenuation
     - Distance-independent term, from 0 to 1000000.
   * - Linear attenuation
     - Coefficient of distance, from 0 to 1000000 [1/m].
   * - Quadratic attenuation
     - Coefficient of squared distance, from 0 to 1000000 [1/m^2].
   * - Direction X, Y, Z
     - Spotlight direction. Each component ranges from −1 to 1. At least one must be nonzero.
   * - Beam width
     - Angle of the region of constant intensity, from 0 to 180 degrees.
   * - Cutoff angle
     - Outer limit of the beam, from 0 to 180 degrees.
   * - Exponent
     - Falloff outside the central beam, from 0 to 1000000.

Camera device field of view and clipping distances
--------------------------------------------------------------------------------------------

Select a camera with a normal lens in the Device Tuner dialog. For fisheye cameras and range sensors, only Enabled is available.

.. list-table:: Camera device field of view and clipping distances
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Field of view
     - 0.01–179.99 degrees. A larger value shows more of the scene at a given distance.
   * - Near clip distance
     - 0.0001–100000 m. Objects closer than this are omitted.
   * - Far clip distance
     - 0.001–1000000 m. Objects farther away are omitted. Set this above the near distance.

.. seealso::

   :doc:`/plugins/vfx-plugin`, :doc:`/plugins/tpv-camera-plugin`
