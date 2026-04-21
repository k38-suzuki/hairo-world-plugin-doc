.. index:: PHITS, Viewing cross sections of a dose distribution

PHITS Plugin
===============

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Use a color map to examine results on a plane. You can open a saved distribution or run an external calculation.

Set ``BUILD_PHITS_PLUGIN=ON`` when building Choreonoid. The plugin requires a UNIX-like system and the Body plugin.

Viewing cross sections of a dose distribution
------------------------------------------------

This example uses a Tank equipped with radiation instruments. Enable GLVisionSimulator for the camera and ``BUILD_PHITS_SAMPLES=ON`` for the supplied model and controller.

.. code-block:: text

   sample/Phits/sample/phits/sample/Tank-phits.cnoid

The projects ``Tank-phits.cnoid``, ``Tank-phits2.cnoid``, ``Tank-phits3.cnoid`` and the QAD example ``qad1.cnoid`` have no precomputed distribution. Load or calculate a matching distribution before measuring dose.

To try a precomputed distribution, build with ``ENABLE_QAD=ON`` and ``BUILD_QAD_SAMPLES=ON``. Open one of the projects from ``qad2-1.cnoid`` through ``qad2-7.cnoid`` in ``sample/Phits/sample/qad/sample/``.

#. If a distribution is already loaded, check the dose distribution item to display it. To use your own .gbin file, open it with the dose distribution loader.
#. Right-click it and open PHITS settings. Select XY and change the position to compare sections.
#. Switch from linear to logarithmic colors while keeping the same section.
#. For a new calculation, use a project with source and material definitions. Set the ranges below, right-click the item and choose PHITS - Start. Wait for completion or select Stop to interrupt.

.. figure:: images/PHITS-flow.svg
   :align: center
   :alt: Opening or calculating a distribution and selecting a section

   Opening or calculating a distribution and selecting a section

.. list-table:: Calculation and display settings
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Code
     - Select PHITS or, when available, QAD. Install the external runtime separately.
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
   * - Message output
     - Displays external calculation progress in the Message View.
   * - Color scale
     - Linear shows differences in value. Logarithmic helps compare orders of magnitude.
   * - Default nuclide table
     - File defining radioactive nuclides.
   * - Element table
     - File defining the elements in the materials.

Dose meters and gamma cameras
--------------------------------

#. Add a DoseSimulator item under the simulator. Check the color scale and default shielding table.
#. Move a vehicle with a DoseMeter through the distribution and observe the display.
#. Add a GammaImager item under the body with a gamma camera. Select its gamma image visualization child and check histories, batches and message output.
#. Right-click the visualization item and choose PHITS - Start. Select this item specifically to compute the camera image instead of the entire distribution.

.. list-table:: Definition files
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Default nuclide table
     - Nuclide definitions for the gamma imager.
   * - Element table
     - Element definition file.
   * - Energy filter
     - File defining the energy range of interest.

.. note::

   Tank uses GLVisionSimulatorItem for its cameras. The context menu does not provide an energy filter editor.

.. warning::

   The example illustrates simulation controls. Do not use its colors or numerical results to assess safety at a real work site.

.. index:: DoseMeter

.. _device-dosemeter:

DoseMeter node
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Places a dosimeter on the robot within a simulated dose distribution.

.. list-table:: DoseMeter fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``DoseMeter``
   * - ``on``
     - Shows or hides the dosimeter. Defaults to ``false``.
   * - ``color``
     - RGB display colour. Defaults to white, ``[ 1, 1, 1 ]``.
   * - ``material``
     - Name of the shielding material. Empty by default.
   * - ``thickness``
     - Shield thickness. Defaults to 0. To enable shielding, specify a material and a positive thickness.
   * - ``offset_dose``
     - Initial accumulated dose. Defaults to 0.

Fields common to gamma cameras
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For PinholeCamera and ComptonCamera, set the size of the optical image separately from the grid used for the radiation distribution.

.. list-table:: Gamma camera fields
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

The pinhole camera in ``sample/Phits/sample/phits/model/Tank.body`` uses a 640 × 480 image and a 10 × 10 radiation grid. The following excerpt shows the relevant settings.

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

PinholeCamera node
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defines a camera that uses radiation passing through a small opening in a shield.

.. list-table:: PinholeCamera fields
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

ComptonCamera node
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Defines a Compton camera with a scatterer and an absorber.

.. list-table:: ComptonCamera fields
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

Operating notes
------------------

If GammaData is missing, check that the distribution was loaded in the same world. External calculations require phits.sh or QAD-CGGP2R. The QAD option appears when PATH includes QADGP2R.


.. seealso::

   :doc:`/plugins/vfx-plugin`, :doc:`/plugins/resource-monitor-plugin`
