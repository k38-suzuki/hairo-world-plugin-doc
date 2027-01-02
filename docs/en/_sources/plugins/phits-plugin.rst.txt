.. index:: PHITS, Viewing cross sections of a dose distribution

PHITS Plugin
===============

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Use a color map to examine results on a plane. You can open a saved distribution or run an external calculation.

Set ``BUILD_PHITS_SAMPLES=ON`` when building Choreonoid. Required plugins include Body. A UNIX-like system is required.

Viewing cross sections of a dose distribution
------------------------------------------------

Start with the box shield example. After building the plugin, open the following project in the plugin collection. It loads a precomputed distribution from ``sample/PHITS/test/BoxShield.gbin`` without running an external program.

.. code-block:: text

   sample/PHITS/project/QAD/BoxShield.cnoid

#. If a distribution is already loaded, check the dose distribution item to display it. To use your own .gbin file, open it with the dose distribution loader.
#. Right-click it and choose **Configuration of PHITS**. Select XY and change the position to compare sections.
#. Switch from linear to logarithmic colors while keeping the same section.
#. For a new calculation, use a project with source and material definitions. Set the ranges below, right-click the item and choose PHITS - Start. Wait for completion or select Stop to interrupt.

.. figure:: images/PHITS-flow.svg
   :align: center
   :alt: Opening or calculating a distribution and selecting a section

   Opening or calculating a distribution and selecting a section

Dose distribution item settings
--------------------------------------------------------------------------------------------

Choosing a sample
~~~~~~~~~~~~~~~~~~~~~

Under ``sample/PHITS/``, ``model/`` contains the models, ``project/`` the projects and ``test/`` the precomputed distributions. Append ``.cnoid`` to the project names below.

* In ``project/QAD/``, compare the shield shapes in ``BoxShield`` and ``CylinderShield``. Each has a ``-Translated`` variant for position and a ``-Rotated`` variant for orientation. These six projects and ``BoxShield-MultipleSources`` include precomputed distributions. ``MultipleSources`` has no saved distribution.
* In ``project/PHITS/``, Tank carries a dose meter and cameras. Use ``Tank-SingleSource`` for one source, ``Tank-MultipleSources`` for several sources and ``Tank-MixedSources`` for a source containing multiple nuclides. The cameras require ``BUILD_GL_VISION_SIMULATOR_PLUGIN=ON``.

For the three Tank projects and ``MultipleSources``, load a distribution matching the source and shield arrangement or calculate it before measuring dose.

PHITS settings dialog of the dose distribution item
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Calculation and section display in the PHITS settings dialog
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Code
     - Select PHITS or QAD. Install the corresponding program before starting a calculation.
   * - Histories (maxcas)
     - Histories per batch, at least 1. Initial value 1000.
   * - Batches (maxbch)
     - Number of batches, 1–1000000. Initial value 2.
   * - X, Y and Z divisions
     - Number of subdivisions along each axis, 2–100. Each defaults to 3.
   * - Axis minimum
     - Lower coordinate on each axis, −100 to 100 m. Default −1 m.
   * - Axis maximum
     - Upper coordinate on each axis, −100 to 100 m. Default 1 m.
   * - Energy divisions
     - Number of energy intervals, 1–100. Default 1.
   * - Minimum energy
     - Lower bound, 0–100 MeV. Default 0 MeV.
   * - Maximum energy
     - Upper bound, 0–100 MeV. Default 10 MeV.
   * - Plane
     - Select XY, YZ or ZX.
   * - Position
     - Set Z for XY, X for YZ or Y for ZX.
   * - Put messages
     - Displays external calculation progress in the Message View.

Dose distribution item in the Property View
--------------------------------------------------------------------------------------------

.. list-table:: Dose distribution item in the Property View
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - ColorScale
     - Linear shows differences in value. Logarithmic helps compare orders of magnitude.
   * - Default nuclide table
     - File defining radioactive nuclides.
   * - Default element table
     - File defining the elements in the materials.

Dose meters and gamma cameras
--------------------------------

#. Add a DoseSimulator item under the simulator. Check ColorScale and Default shield table.
#. Move a vehicle with a DoseMeter through the distribution and observe the display.
#. Add a GammaImager item under the body with a gamma camera. Select its gamma image visualization child and check histories, batches and message output.
#. Right-click the visualization item and choose PHITS - Start. Select this item specifically to compute the camera image instead of the entire distribution.

The default definitions are in ``sample/PHITS/share/default/`` in the plugin collection. The plugin uses ``nuclides.yaml`` for nuclides, ``elements.yaml`` for elements and ``shields.yaml`` for shields. The build places these files in ``default/`` under the shared data directory.

Energy filter of the gamma image visualization item
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Select the gamma image visualization item for the pinhole camera. In the Property View, set **Energy channels**. The default is 60 equal intervals from 0 to 3 MeV.
#. Choose **PHITS** - **Start** from the context menu. If you change the channel count after calculating an image, run the calculation again.
#. When the image data has at least two channels, use **Energy filter** to select the channels to display.

**All energies** uses every channel. For **Energy range**, enter **Minimum energy** and **Maximum energy** in MeV. The image includes each channel that overlaps the specified range.

Select a nuclide to include the channels containing its emission energies. Select a numerical energy band to display just that channel. Other nuclides in the same channel also contribute to the image. Save the project to keep the settings.

.. warning::

   The example illustrates simulation controls. Do not use its colors or numerical results to assess safety at a real work site.

Dosimeter and gamma camera device settings in the body file
--------------------------------------------------------------------------------------------

In the body file’s ``links`` list, add one node per device to the mounting link’s ``elements`` list.

.. index:: DoseMeter

.. _device-dosemeter:

DoseMeter device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Places a dosimeter on the robot within a simulated dose distribution.

.. list-table:: DoseMeter device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``DoseMeter``
   * - ``on``
     - Enables measurement by default (``true``). With ``false``, the dose rate is zero and the accumulated dose stays constant.
   * - ``symbol``
     - Shows the meter symbol while measuring. Defaults to ``true``. On the supplied Tank, ``DoseMeter_PNS`` and ``DoseMeter_PWS`` set this to ``false`` to measure with the symbol hidden.
   * - ``color``
     - RGB display colour. Defaults to white, ``[ 1, 1, 1 ]``.
   * - ``material``
     - Enter the shielding material’s ``name`` exactly as it appears in the shielding table, including case. Empty by default.
   * - ``thickness``
     - Shield thickness. Defaults to 0. To enable shielding, specify a material and a positive thickness.
   * - ``offset_dose``
     - Initial accumulated dose. Defaults to 0.

If shielding is enabled and the material is missing from the table or the shielding data cannot be loaded, the Message view reports an error and dose calculation does not start. Check the material name and table path, then restart the simulation.

When you reload a dose distribution during simulation, the result depends on which data failed to load.

* If the distribution file fails to load, dose calculation continues with the previous distribution. Check the file and reload it.
* If the new distribution loads but the shielding data fails to load, the dose rate and accumulated dose stop updating. The displayed values are the last readings before the failure. Check the shielding table and reload the distribution.

Fields common to gamma camera devices
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For PinholeCamera and ComptonCamera, set the size of the optical image separately from the grid used for the radiation distribution.

.. list-table:: Gamma camera device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``resolution``
     - Number of horizontal and vertical divisions of the radiation grid. Defaults to ``[ 8, 8 ]``.
   * - ``material``
     - Material name for the calculation. Empty by default.
   * - ``on``
     - Set to ``true`` to enable the camera.
   * - ``format``
     - Use ``COLOR`` to capture colour images.
   * - ``width``
     - Image width. Defaults to 640 pixels.
   * - ``height``
     - Image height. Defaults to 480 pixels.
   * - ``field_of_view``
     - Field of view. Defaults to approximately 45 degrees.
   * - ``frame_rate``
     - Frames per second. Defaults to 30.
   * - ``near_clip_distance``
     - Near clipping distance. Defaults to 0.04 m.
   * - ``far_clip_distance``
     - Far clipping distance. Defaults to 200 m.
   * - ``lens_type``
     - Use ``NORMAL`` for a standard lens, ``FISHEYE`` for a fisheye lens or ``DUAL_FISHEYE`` for two fisheye lenses.
   * - ``optical_frame``
     - Optical frame convention. Choose ``gl`` (default), ``cv`` or ``robotics``.
   * - ``optical_frame_rotation``
     - Additional rotation of the optical frame, given as an axis and angle.

The pinhole camera in ``sample/PHITS/model/tank/Tank.body`` uses a 640 × 480 image and a 10 × 10 radiation grid. The following excerpt shows the relevant settings.

.. code-block:: yaml

   elements:
     -
       type: PinholeCamera
       name: PinholeCamera
       format: COLOR
       width: 640
       height: 480
       resolution: [ 10, 10 ]
       material: Tungsten

.. index:: PinholeCamera

.. _device-pinholecamera:

PinholeCamera device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defines a camera that uses radiation passing through a small opening in a shield.

.. list-table:: PinholeCamera device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``PinholeCamera``
   * - ``thickness``
     - Shield thickness. Defaults to 2 cm.
   * - ``pinhole_opening``
     - Size of the pinhole opening. Defaults to 0.5 cm.

The loader also reads ``type: GammaCamera`` as a pinhole camera.

.. index:: ComptonCamera

.. _device-comptoncamera:

ComptonCamera device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defines a Compton camera with a scatterer and an absorber.

.. list-table:: ComptonCamera device fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``ComptonCamera``
   * - ``element_width``
     - Detector element width. Defaults to 0.5 cm.
   * - ``scatterer_thickness``
     - Scatterer thickness. Defaults to 0.5 cm.
   * - ``absorber_thickness``
     - Absorber thickness. Defaults to 0.5 cm.
   * - ``distance``
     - Separation between the scatterer and the absorber. Defaults to 5.5 cm.
   * - ``arm``
     - Angular resolution used in image reconstruction. Defaults to 6 degrees.

.. seealso::

   :doc:`/plugins/vfx-plugin`, :doc:`/plugins/resource-monitor-plugin`
