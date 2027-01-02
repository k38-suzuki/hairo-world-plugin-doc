Step 0 — Building the Drone model
=====================================================================

.. contents:: Contents
   :local:
   :depth: 2

The Drone model
---------------------------------

Build the aircraft shown here. Four rotors support the airframe, which carries a camera, an inertial measurement unit (IMU) and a battery.

.. figure:: images/step0-1.png
   :width: 320px
   :align: center
   :alt: Drone

   Drone

Parts of the model
---------------------------------------

A link represents a rigid part. Start with CHASSIS and attach four links in front-right, front-left, rear-left and rear-right order. Each has visible geometry and a device that produces thrust.

.. figure:: images/step0-2.png
   :width: 320px
   :align: center
   :alt: Chassis and four rotor links

   Chassis and four rotor links

Preparing the file
---------------------------------------

Create ``drone.body`` in a text editor. Add the excerpts in sequence. Refer to :doc:`drone` to check the indentation.

YAML conventions
-----------------------------------

Separate a key from its value with a colon and a space. Align sibling keys using spaces. A dash starts a list entry. Brackets enclose inline lists of comma-separated values. Select YAML highlighting in the editor to check the structure.

File header
-------------------------

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 1-5

These entries identify the format, its version, the angle unit and the model. The example uses version 1.0 with degrees. Version 2.0 fixes angles in degrees and uses keys such as ``format_version``.

Listing links
-----------------------------

Place all entries at the same level under ``links``. List the root first and identify the parent in each child entry.

Link entries
---------------------------

.. list-table:: Link fields
   :header-rows: 1
   :widths: 32 68

   * - Key
     - Meaning
   * - name
     - Unique link name
   * - parent
     - Parent link name
   * - translation
     - Origin relative to the parent (m)
   * - rotation
     - Axis and angle
   * - jointType
     - Joint type
   * - jointAxis
     - Axis of rotation or travel
   * - jointRange
     - Limits of travel
   * - jointId
     - Numeric joint ID
   * - centerOfMass
     - Local centre of mass (m)
   * - mass
     - Mass (kg)
   * - inertia
     - Inertia matrix about the centre of mass (kg·m²)
   * - elements
     - Shapes, devices and other components

Defining the chassis
-------------------------------------------

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 6-16

Root placement
-------------------------------

CHASSIS has no parent. Its origin starts 3 cm above the world origin. A ``free`` joint permits both translation and rotation.

Mass and inertia
-----------------------------------

Place the centre of mass at the origin and set the mass to 0.093 kg. Enter the nine inertia coefficients row by row. Only the diagonal terms are nonzero here.

Chassis geometry
-----------------------------------

Each ``Shape`` combines geometry and appearance. Rotate two thin boxes by opposite angles of 42 degrees to form a cross and place a translucent box above them.

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 17-36

.. list-table:: Material properties
   :header-rows: 1
   :widths: 32 68

   * - Key
     - Meaning
   * - ambient
     - Ambient reflection
   * - diffuse
     - Diffuse colour
   * - emissive
     - Emitted colour
   * - specular
     - Specular colour
   * - specular_exponent
     - Concentration of highlights
   * - shininess
     - Surface shininess
   * - transparency
     - Opacity decreases from opaque at 0 to transparent at 1.

Inspecting the partially built model
---------------------------------------------------------------------------

Save the file, load it as a body from the File menu and check Drone in the item tree. Compare the chassis with the figure. If loading fails, look for the offending line in the Message view.

.. figure:: images/step0-3.png
   :width: 320px
   :align: center
   :alt: Chassis in the scene

   Chassis in the scene

Naming a reusable value
-------------------------------------------------

The anchor ``&BodyAppearance`` gives the material a name for reuse.

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 26-26

Adding elements
---------------------------------

Align the dash of each new shape with the preceding entries under ``elements``. Devices belong in this list too.

Using aliases
-----------------------------

Use ``*BodyAppearance`` on the second arm. Editing the anchored colour now affects both arms.

Adding devices
-------------------------------

Give each device a type and a name so the controller can find it. Attach the next three devices to CHASSIS.

Camera settings
---------------------------------

.. list-table:: Camera fields
   :header-rows: 1
   :widths: 32 68

   * - Key
     - Meaning
   * - type
     - Camera
   * - format
     - COLOR for RGB, DEPTH for depth, COLOR_DEPTH for both, POINT_CLOUD for points or COLOR_POINT_CLOUD for coloured points
   * - lens_type
     - For colour images choose NORMAL, FISHEYE or DUAL_FISHEYE.
   * - on
     - Power state (true or false)
   * - width
     - Width in pixels
   * - height
     - Height in pixels, derived from width for fisheye lenses
   * - field_of_view
     - Viewing angle, omitted for DUAL_FISHEYE
   * - near_clip_distance
     - Near clipping distance (m)
   * - far_clip_distance
     - Far clipping distance (m)
   * - frame_rate
     - Frames per second
   * - optical_frame
     - Optical frame convention, gl, cv or robotics

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 37-53

Positioning the camera
-----------------------------------------------

The default gl frame looks along −Z with +Y up. In robotics, +X points ahead and +Z points up. Move the camera 32.5 mm forward and combine the two rotations to face the nose.

Lens geometry
-----------------------------

The cylinder under the camera’s own ``elements`` should appear as a small lens at the nose.

.. figure:: images/step0-4.png
   :width: 320px
   :align: center
   :alt: Camera on the nose

   Camera on the nose

Inertial measurements
---------------------------------------------

.. list-table:: IMU fields
   :header-rows: 1
   :widths: 32 68

   * - Key
     - Meaning
   * - type
     - IMU
   * - max_acceleration
     - Acceleration limit per axis (m/s²)
   * - max_angular_velocity
     - Angular speed limit (rad/s)

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 54-58

Battery settings
-----------------------------------

Add a :ref:`BatteryDevice <device-batterydevice>` to the chassis. Set the full capacity (``maxCapacity``) to 1100 mAh and current draw (``current``) to 5077 mA. The field ``max_capacity`` in the reference corresponds to ``maxCapacity`` in this example.

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 59-63

Adding a rotor link
-----------------------------------------

Return to the ``links`` list. Attach ROTOR_FR to CHASSIS.

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 64-80

Relative placement
---------------------------------------

The offset is 40 mm forward, 45 mm right and 15 mm up. Wireframe mode reveals the rotor inside the box.

.. figure:: images/step0-5.png
   :width: 320px
   :align: center
   :alt: Rotor in wireframe view

   Rotor in wireframe view

Specifying a joint
---------------------------------------

To test a hinge, temporarily replace ``jointType: fixed`` on the front-right link with these entries. A sliding joint uses ``prismatic`` and an axis of travel.

.. code-block:: yaml

   jointType: revolute
   jointAxis: -Z
   jointRange: unlimited
   jointId: 0

Testing the joint
-------------------------------------

Reload the model. Move slider 0 in the Joint Displacement view. An unlimited joint has a slider spanning −360 to +360 degrees.

.. figure:: images/step0-6.png
   :width: 320px
   :align: center
   :alt: Joint displacement slider

   Joint displacement slider

You can also drag the part in scene edit mode. Restore the fixed joint used by the supplied model after this test.

.. figure:: images/step0-7.png
   :width: 320px
   :align: center
   :alt: Rotated joint

   Rotated joint

RigidBody elements
---------------------------------------

For a composite link, give each RigidBody its own centre of mass, mass and inertia. Their placements determine the combined properties.

Transform elements
---------------------------------------

Group elements under a Transform to move them together. The following rotation about Z and translation move the group 20 cm forward after a quarter turn.

.. code-block:: yaml

   rotation: [ 0, 0, 1, 90 ]
   translation: [ 0.2, 0, 0 ]

Local transformations
---------------------------------------------

To move just one RigidBody, put ``translation`` and ``rotation`` directly on that node.

Front-right rotor
-------------------------------------

Thrust acts along local +Z. Add a Rotor beside the cylinder in the elements list.

Name the front-right rotor ``Rotor_FR`` and set ``symbol: false`` to hide its thrust direction marker. See the :ref:`Rotor device settings <device-rotor>` for thrust limits and offsets.

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 81-81

Front-left rotor
-----------------------------------

Reverse the Y offset, reuse the front shape and give the device a new name.

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 82-95

Rear-left rotor
---------------------------------

Use a negative X offset and a different colour for the rear pair.

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 96-113

Rear-right rotor
-----------------------------------

Reuse the rear shape and give both X and Y negative offsets. Save, reload and compare the result with the figure.

.. literalinclude:: src/drone/drone.body
   :language: yaml
   :lines: 114-127

.. figure:: images/step0-8.png
   :width: 320px
   :align: center
   :alt: Finished model

   Finished model
