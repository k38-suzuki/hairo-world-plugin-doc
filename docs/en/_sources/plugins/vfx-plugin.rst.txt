.. index:: VFX, Adding noise and distortion to camera images

VFX Plugin
=============

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Apply effects at selected locations or times along the same route. Observe the camera output in the Image View. The Scene View continues to show the original scene.

Set ``BUILD_GL_VISION_SIMULATOR_PLUGIN=ON`` when building Choreonoid. Required plugins include Body, GLVisionSimulator, SimpleCollider.

Adding noise and distortion to camera images
-----------------------------------------------

This example uses **Tank.cnoid**. Use Tank's Kinect camera. Add a VFX Vision Simulator under AISTSimulator and a MultiCollider of type VFX under World.

#. Set the target body to Tank and the target sensor to Kinect. Disable any GL Vision Simulator processing the same camera.
#. Name the region VFXCollider1. Enter position ``-1 -0.5 0.5`` and size ``1 1 1``.
#. Right-click the region, choose VFX, change only the standard deviation to 0.1 and click OK.
#. Run AISTSimulator and select Tank's Kinect on the image toolbar. Drive forward and compare frames before and after entering the box. To test timed effects, restore the region settings, specify an event file and restart.

.. figure:: images/VFX.png
   :align: center
   :alt: Adjusting one image parameter at a time

   Adjusting one image parameter at a time

VFX Configuration dialog for the MultiCollider item
--------------------------------------------------------------------------------------------

.. list-table:: VFX Configuration dialog for the MultiCollider item
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Hue
     - First hsv component, 0–1. Changes the hue.
   * - Saturation
     - Second hsv component, 0–1. Controls color intensity.
   * - Value
     - Third hsv component, 0–1. Controls brightness.
   * - Red, green and blue (rgb)
     - Color channel adjustments, each 0–1.
   * - Coeff B (coef_b)
     - Distortion coefficient, −1 to 0. Try a grid pattern at zero and then a small negative value.
   * - Coeff D (coef_d)
     - Magnification, 1–32. The reference value in the dialog is 1.
   * - Std Dev (std_dev)
     - Strength of variations across the image, 0–1.
   * - Gamma-ray hits per megapixel per frame
     - Set ``gamma_hits_per_megapixel`` to a nonnegative integer. The default is 0. The value is the mean number of hits per million pixels in one frame.
   * - Salt Amount
     - Amount of white speckling (salt_amount), 0–1.
   * - Salt Chance
     - Probability of adding white noise (salt_chance), 0–1.
   * - Pepper Amount
     - Amount of black speckling (pepper_amount), 0–1.
   * - Pepper Chance
     - Probability of adding black noise (pepper_chance), 0–1.
   * - Mosaic Chance
     - Probability of mosaic processing (mosaic_chance), 0–1.
   * - Kernel
     - Block size (kernel), 8–64. Larger blocks produce a coarser image.

Event file for the VFX Vision Simulator item
--------------------------------------------------------------------------------------------

Select the VFX Vision Simulator item. Set Event file in the Property View to the YAML file described below.

.. list-table:: Event file for the VFX Vision Simulator item
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Event file
     - Specify the YAML path on the VFX Vision Simulator. The file loads at startup.

Camera device effects in the body file
--------------------------------------------------------------------------------------------

To apply noise continuously to one camera, add the following fields alongside ``name`` in its body file entry. Save and reload the body, select the camera as a target of the VFX Vision Simulator and start the simulation. No region or event file is required.

.. code-block:: yaml

   apply_camera_effect: true
   gamma_hits_per_megapixel: 1000

Random bright spots simulate gamma-ray noise in the image. At 640 × 480 pixels, this example produces about 307 hits per frame on average. This effect is independent of any dose distribution.

``apply_camera_effect`` defaults to ``true``. Setting it to ``false`` disables only the camera-specific effects. If a value is out of range, the Message View shows a warning and the simulator ignores the camera-specific settings for that camera.

Event times and target regions in the event file
--------------------------------------------------------------------------------------------

.. code-block:: yaml

   events:
     -
       name: Noise
       std_dev: 0.3
       coef_d: 1.0
       begin_time: 0.0
       end_time: 5.0
       duration: 0.0
       cycle: [ 0.0, 0.0 ]
       target_collider: [ VFXCollider1 ]

.. list-table:: Event timing and targets
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - events
     - List of events.
   * - name
     - Event name. Loading an event creates a VFXEventItem.
   * - target_collider
     - Array of region names. Use the names of the colliders here.
   * - begin_time
     - First instant of the effect in seconds, inclusive.
   * - end_time
     - End in seconds, exclusive.
   * - duration
     - Duration from the start in seconds. The effective end is the later of end_time and begin_time plus duration.
   * - cycle
     - Two positive values repeat the event after the first interval. With [ 2, 3 ], it waits three seconds and runs for two.

Comparing the two regions
----------------------------

Add VFXCollider2 with the dimensions below. The supplied vfx_events.yaml sets a standard deviation of 0.3 in VFXCollider1 for the first five seconds. In the next five seconds it sets a mosaic chance of 0.3 in VFXCollider2. Move the camera into each region during its own interval.

.. figure:: images/eventtime.svg
   :align: center
   :alt: Regions and time windows in vfx_events.yaml

   Regions and time windows in vfx_events.yaml

Camera positions
-------------------

.. list-table:: Example regions
   :header-rows: 1
   :widths: 28 32 40

   * - Name
     - Center [m]
     - Size [m]
   * - VFXCollider1
     - −1, −0.5, 0.5
     - 1 × 1 × 1
   * - VFXCollider2
     - 0, −0.5, 0.5
     - 1 × 1 × 1

Common properties of the VFX Vision Simulator item
--------------------------------------------------------------------------------------------

.. figure:: images/VFXVisionSimulatorItem.png
   :align: center
   :alt: Rendering and sensor properties inherited from GL Vision and the event file field

   Rendering and sensor properties inherited from GL Vision and the event file field

For range sensors, a scale factor adjusts the resolution of the image used to calculate distances. Set this factor to 1 or higher.

.. list-table:: Common vision properties
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Target bodies
     - Body names to process. Use Tank here.
   * - Target sensors
     - Names of sensors mounted on those bodies. Use Kinect here.
   * - Maximum frame rate
     - Upper limit on images per second. Default 1000.
   * - Maximum latency [s]
     - Maximum delay before an image becomes available. Default 1 s.
   * - Record vision data
     - Includes images and related data in the recording. Monitor memory usage.
   * - Thread mode
     - Choose joint rendering, one thread per sensor or one per screen.
   * - Best effort
     - Controls whether the simulation waits for image updates when rendering falls behind.
   * - All scene objects
     - Includes other scene items in rendering.
   * - Depth error
     - Error added to the measured depth.
   * - Background color
     - RGB color where no object appears.
   * - Headlight
     - Enables light shining forward from the viewpoint.
   * - World light
     - Enables world illumination.
   * - Additional lights
     - Enables lights attached to models and other objects.
   * - Anti-aliasing
     - Smooths jagged outlines.
   * - MSAA level
     - Selects the sampling level for smoother edges.
   * - Infinite far clip
     - Changes clipping of distant objects.

.. seealso::

   :doc:`/plugins/simple-collider-plugin`, :doc:`/plugins/device-tuner-plugin`, :doc:`/plugins/tpv-camera-plugin`
