Device node reference
==================================================================

In a body file, you can specify which devices a robot carries and where and how they are mounted. This page covers the devices provided by the CFD and MotionCapture plugins. Load the plugin that provides each device before opening the model.

.. contents:: Contents
   :local:
   :depth: 1

Fields common to devices
------------------------------------------------------------------

Add one node per device to the ``elements`` list of the link that carries it.

.. list-table:: Device identification and placement
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - Device type. Use the exact capitalization shown below.
   * - ``name``
     - Device name. If the controller looks up a device by name, use the name it expects.
   * - ``id``
     - Integer identifying a device among devices of the same type.
   * - ``translation``
     - Mounting position in metres, given as ``[ x, y, z ]`` in the parent frame. Defaults to the parent origin.
   * - ``rotation``
     - Orientation relative to the parent, given as ``[ x, y, z, angle ]``. The first three values specify the rotation axis. Format 2.0 uses degrees. By default the device faces the same way as its parent.

The following excerpt mounts a rotor on a chassis link. If the link already has an ``elements`` list, append the rotor to that list.

.. code-block:: yaml

   links:
     -
       name: CHASSIS
       elements:
         -
           type: Rotor
           name: Rotor_FR
           translation: [ 0.04, -0.045, 0.015 ]
           thrust_range: [ 0, 2 ]
           symbol: false

Here the rotor accepts thrust commands from 0 to 2 N. Use a controller to supply the command.

.. index:: Thruster

.. _device-thruster:

Thruster node
------------------------------------------------------------------

Defines an underwater thruster. Positive thrust acts along the local positive X axis. Thrust applies when the link origin is inside a fluid region with a density of at least 500 kg/m³. See :doc:`/plugins/cfd-plugin`.

.. list-table:: Thruster fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``Thruster``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``symbol``
     - Shows a symbol in the Scene View. Defaults to ``true``.
   * - ``thrust_range``
     - Thrust limits in newtons, given as ``[ minimum, maximum ]``. By default thrust can act in either direction.
   * - ``thrust_offset``
     - Thrust added after limiting the command to the specified range. Defaults to 0 N.
   * - ``torque_offset``
     - Offset added to the torque about the thrust axis. Defaults to 0 N·m.

.. index:: Rotor

.. _device-rotor:

Rotor node
------------------------------------------------------------------

Defines a rotor for flight. Positive thrust acts along the local positive Z axis. Thrust applies when the link origin is inside a fluid region with a density of below 500 kg/m³. See :doc:`/plugins/cfd-plugin`.

.. list-table:: Rotor fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``Rotor``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``symbol``
     - Shows a symbol in the Scene View. Defaults to ``true``.
   * - ``thrust_range``
     - Thrust limits in newtons, given as ``[ minimum, maximum ]``. The default minimum is 0 with no practical upper limit.
   * - ``thrust_offset``
     - Thrust added after limiting the command to the specified range. Defaults to 0 N.
   * - ``torque_offset``
     - Offset added to the torque about the thrust axis. Defaults to 0 N·m.

.. index:: BatteryDevice

.. _device-batterydevice:

BatteryDevice node
------------------------------------------------------------------

Tracks remaining charge from current and elapsed time. See :doc:`/plugins/cfd-plugin`.

.. list-table:: BatteryDevice fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``BatteryDevice``
   * - ``max_capacity``
     - Full charge in mAh. Use a positive finite value. The default imposes no practical limit.
   * - ``current``
     - Current in milliamperes. Positive values discharge the battery and negative values charge it. Defaults to 0 mA.

With ``max_capacity`` set to 1000 and ``current`` to 2000, a fully charged battery has 900 mAh remaining after 180 seconds.

.. index:: PassiveMarker

.. _device-passivemarker:

PassiveMarker node
------------------------------------------------------------------

Places a marker at the point to track. See :doc:`/plugins/motion-capture-plugin`.

.. list-table:: PassiveMarker fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``PassiveMarker``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``radius``
     - Marker radius. Defaults to 0.05 m.
   * - ``color``
     - RGB colour. Defaults to red, ``[ 1, 0, 0 ]``.
   * - ``transparency``
     - Transparency from 0 (opaque, the default) to 1 (transparent).
   * - ``symbol``
     - Shows a symbol in the Scene View. Defaults to ``true``.

.. index:: ScopeDevice

.. _device-scopedevice:

ScopeDevice node
------------------------------------------------------------------

Defines the viewing volume for marker detection. The device looks along its positive X axis. See :doc:`/plugins/motion-capture-plugin`.

.. list-table:: ScopeDevice fields
   :header-rows: 1
   :widths: 29 71

   * - Field
     - Description
   * - ``type``
     - ``ScopeDevice``
   * - ``on``
     - Enables the device. Defaults to ``true``.
   * - ``field_of_view``
     - Horizontal field of view in degrees, greater than 0 and less than 180. Defaults to 65.
   * - ``far_distance``
     - Depth along the viewing axis. Use a positive distance. Defaults to 10 m.
   * - ``aspect_ratio``
     - Width and height of the viewing area as a ratio of two positive numbers. Defaults to ``[ 16, 9 ]``.
   * - ``diffuse``
     - RGB diffuse colour of the viewing volume. Defaults to ``[ 1, 0, 0 ]``.
   * - ``ambient_intensity``
     - Ambient reflectance. Defaults to 0.
   * - ``shininess``
     - Surface shininess. Defaults to 0.
   * - ``transparency``
     - Transparency from 0 (opaque, the default) to 1 (transparent).
