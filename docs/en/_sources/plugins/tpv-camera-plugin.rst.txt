.. index:: TPVCamera, Following a vehicle from behind

TPVCamera Plugin
===================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Use a body-synchronized camera to keep the robot and its surroundings visible during turns.

Required plugins include Body.

Following a vehicle from behind
----------------------------------

This example uses **Tank.cnoid**. Attach the camera to Tank.

#. Create a BodySyncCamera item under Tank and select it in the Scene View camera selector.
#. Right-click the camera and choose TPV settings. Enable Show TPV. Adjust the distance until the whole vehicle fits.
#. Raise the elevation to see the floor and vehicle together. Change the orbit angle to inspect the side.
#. Turn Tank and watch the view follow. Click Recenter to return to the reference direction.

.. figure:: images/tpv.png
   :align: center
   :alt: Follow settings for one synchronized camera

   Follow settings for one synchronized camera

.. list-table:: Camera settings
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Show TPV
     - Enables the third-person view for this camera.
   * - Follow heading smoothly
     - Softens viewpoint changes during sharp turns.
   * - Hide foreground up to the body
     - Excludes intervening objects from the rendered area while leaving them in the world.
   * - Distance [m]
     - 0.1–100. Larger values move the viewpoint farther away.
   * - Elevation [deg]
     - −75 to 80. Positive values look down from above.
   * - Orbit angle [deg]
     - −180 to 180. Moves the viewpoint around the vehicle.
   * - Field of view [deg]
     - 15–110. Larger values show more at the same distance.
   * - Recenter
     - Resets the orbit angle to zero.

Operating notes
------------------

If Show TPV is disabled, leave the settings dialog open and move the camera under the body you want to follow in the item tree.

The observer camera in the Scene View is independent of the sensor image in the Image View.

.. note::

   Defaults are 1 m distance, 15 degrees elevation, 0 degrees orbit and 45 degrees field of view. TPV and smooth following start off. Foreground hiding starts on.


.. seealso::

   :doc:`/plugins/world-edit-plugin`, :doc:`/plugins/device-tuner-plugin`
