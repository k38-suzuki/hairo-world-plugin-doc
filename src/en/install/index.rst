Installation
========================

Obtaining the source
--------------------------

Following a change in software distribution policy, the Japan Atomic Energy Agency (JAEA) supplies HAIROWorldPlugin by application. Public GitHub distribution has ended.

:download:`Download the application form (PDF, Japanese) <application-form.pdf>`

#. Fill in the shaded fields. Submit the completed PDF electronically without printing it.
#. Sign **both** the application and the pledge. In Acrobat, select a signature field and create a self-signed digital ID. Enter your name and email address, save the ID to a file and use it to sign. You may also insert a scan of your signature.
#. Include your affiliation and name in the filename, following the example ``利用申込書__HAIROWorldPlugin(ヤマト大学 佐々木サトシ).pdf``.
#. Email the PDF to ``suzuki.kenta38[a]jaea.go.jp``, substituting ``@`` for ``[a]``.

JAEA will email download instructions after acceptance. Extract the package under ``ext`` in the Choreonoid source tree.

.. code-block:: text

   choreonoid/
   ├─ CMakeLists.txt
   ├─ ext/
   │  └─ hairo-world-plugin/
   │     ├─ CMakeLists.txt
   │     ├─ src/
   │     ├─ sample/
   │     └─ misc/script/
   └─ build/

Configuring the build with CMake
--------------------------------------------

In the build directory (``choreonoid/build`` above), run

.. code-block:: bash

   cmake ..

The two dots select the parent directory. CMake checks library dependencies and updates the Makefile. In the same directory, run

.. code-block:: bash

   ccmake ..

Set ``BUILD_HAIRO_WORLD_PLUGIN`` to **ON**. After editing a setting, press ``c`` to configure and ``g`` to generate the Makefile.

.. note::

   The previous installation instructions describe automatic inclusion of the plugin following the removal of this option on 21 December 2022. The revision covered here provides the option and defaults to **ON**. Change any cached **OFF** value to **ON**.

Building and installing Choreonoid
--------------------------------------------

After generating the Makefile, run this command in the build directory.

.. code-block:: bash

   make

You can run Choreonoid directly from the build tree. For a separate installation, choose a writable ``CMAKE_INSTALL_PREFIX`` during configuration and run ``cmake --install build`` from the source root after building. See the `Choreonoid build guide <https://choreonoid.org/en/manuals/latest/install/build-ubuntu.html>`__ for details.

Build settings for exercises and samples
----------------------------------------------------

.. list-table:: Additional options for the exercises
   :header-rows: 1
   :widths: 32 68

   * - Option
     - Purpose
   * - BUILD_SIMPLE_CONTROLLER_SAMPLES
     - Provides the Tank controller and the camera capture example.
   * - BUILD_DJI_SAMPLE
     - Provides SimpleTello and TelloJoystickController (ON by default).
   * - BUILD_BOSDYN_SAMPLES
     - Provides joystick control examples for Spot and SpotArm.
   * - BUILD_KINOVA_SAMPLES
     - Provides joystick control examples for Gen2, Gen3 and Gen3lite.
   * - BUILD_CPR_SAMPLES
     - Provides the Clearpath Robotics models.
   * - BUILD_NARREC_SAMPLES
     - Provides the NARREC environment models.
   * - BUILD_SCENE_EFFECTS_PLUGIN
     - Builds the scene effects required by the WRS packages.
   * - BUILD_WRS2018
     - Enables a prerequisite shared by the two competition packages.

Locating a plugin
-----------------------------------------------------------------------------------

Check the Message View for plugin loading messages at startup. Body Generator appears in the Tools menu, for example, while Device Tuner is available when you right-click a body. If the command is missing, check the build settings below.

Building from source
-----------------------------------------------------------------------------------

The commands below assume an Ubuntu system ready to build Choreonoid. Place the plugin collection in ``ext/hairo-world-plugin`` and run the commands from the Choreonoid source directory. You only need to do this when building or updating the software.

.. code-block:: bash

   cmake -S . -B build -DENABLE_GUI=ON -DENABLE_GETTEXT=ON -DBUILD_HAIRO_WORLD_PLUGIN=ON -DBUILD_GL_VISION_SIMULATOR_PLUGIN=ON -DBUILD_SIMPLE_CONTROLLER_SAMPLES=ON
   cmake --build build -j4
   build/bin/choreonoid sample/SimpleController/Tank.cnoid

.. note::

   To include an optional feature, add its switch to the CMake command in the form ``-DNAME=ON`` and rebuild. Install the required libraries first. Building a single plugin target may leave out the models and controllers needed by the project.

Plugin settings
-----------------------------------------------------------------------------------

.. list-table:: Files and views
   :header-rows: 1
   :widths: 25 31 44

   * - Plugin
     - Build option
     - Required plugins
   * - :doc:`/plugins/file-browser-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body
   * - :doc:`/plugins/system-ui-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Choreonoid core
   * - :doc:`/plugins/resource-monitor-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body
   * - :doc:`/plugins/world-edit-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body
   * - :doc:`/plugins/tpv-camera-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body

.. list-table:: Bodies and regions
   :header-rows: 1
   :widths: 25 31 44

   * - Plugin
     - Build option
     - Required plugins
   * - :doc:`/plugins/body-generator-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body
   * - :doc:`/plugins/simple-collider-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body
   * - :doc:`/plugins/cfd-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body, SimpleCollider
   * - :doc:`/plugins/vfx-plugin`
     - BUILD_GL_VISION_SIMULATOR_PLUGIN
     - Body, GLVisionSimulator, SimpleCollider
   * - :doc:`/plugins/netem-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body, SimpleCollider
   * - :doc:`/plugins/openal-plugin`
     - BUILD_OPEN_AL_PLUGIN
     - Body, CFD

.. list-table:: Experiments and recording
   :header-rows: 1
   :widths: 25 31 44

   * - Plugin
     - Build option
     - Required plugins
   * - :doc:`/plugins/task-edit-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body, SimpleCollider
   * - :doc:`/plugins/wrs-util-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body
   * - :doc:`/plugins/motion-capture-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body
   * - :doc:`/plugins/motion-log-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body

.. list-table:: Input and control
   :header-rows: 1
   :widths: 25 31 44

   * - Plugin
     - Build option
     - Required plugins
   * - :doc:`/plugins/joystick-adapter-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Body
   * - :doc:`/plugins/joystick-action-plugin`
     - BUILD_HAIRO_WORLD_PLUGIN
     - Choreonoid core
   * - :doc:`/plugins/pytorch-plugin`
     - BUILD_PYTORCH_PLUGIN
     - Body

.. list-table:: Samples for robots and measurement
   :header-rows: 1
   :widths: 25 31 44

   * - Plugin
     - Build option
     - Required plugins
   * - :doc:`/plugins/device-tuner-plugin`
     - BUILD_DEVICE_TUNER_SAMPLE
     - Body
   * - :doc:`/plugins/aero-effects-plugin`
     - BUILD_AERO_EFFECTS_PLUGIN
     - Body, CFD
   * - :doc:`/plugins/lift-sample-plugin`
     - BUILD_LIFT_SAMPLE
     - Body, CFD
   * - :doc:`/plugins/unsteady-flow-plugin`
     - BUILD_UNSTEADY_FLOW_SAMPLE
     - Body, CFD
   * - :doc:`/plugins/joint-planner-plugin`
     - BUILD_JOINT_PLANNER_PLUGIN
     - Body, OMPL
   * - :doc:`/plugins/frechet-distance-plugin`
     - BUILD_FRECHET_DISTANCE_SAMPLE
     - Body
   * - :doc:`/plugins/radio-sample-plugin`
     - BUILD_RADIO_SAMPLE
     - Body, SimpleCollider
   * - :doc:`/plugins/phits-plugin`
     - BUILD_PHITS_PLUGIN
     - Body

.. list-table:: Samples for peripherals and services
   :header-rows: 1
   :widths: 25 31 44

   * - Plugin
     - Build option
     - Required plugins
   * - :doc:`/plugins/ally-plugin`
     - BUILD_ALLY_PLUGIN
     - JoystickAdapter
   * - :doc:`/plugins/openxr-plugin`
     - BUILD_OPEN_XR_PLUGIN
     - Choreonoid core
   * - :doc:`/plugins/zbar-plugin`
     - BUILD_ZBAR_PLUGIN
     - Body
   * - :doc:`/plugins/icon-preview-plugin`
     - BUILD_ICON_PREVIEW_SAMPLE
     - Body
   * - :doc:`/plugins/s3-client-plugin`
     - BUILD_S3_CLIENT_PLUGIN
     - Choreonoid core
   * - :doc:`/plugins/s3-sample1-plugin`
     - BUILD_S3_CLIENT_PLUGIN
     - S3Client

Additional requirements
-----------------------------------------------------------------------------------

.. list-table:: Libraries and runtime requirements
   :header-rows: 1
   :widths: 31 69

   * - Feature
     - Requirement
   * - VFX
     - Enable BUILD_GL_VISION_SIMULATOR_PLUGIN.
   * - PHITS
     - For the Tank examples, enable BUILD_GL_VISION_SIMULATOR_PLUGIN and BUILD_PHITS_SAMPLES. External calculations require a separate runtime.
   * - QAD
     - Enable ENABLE_QAD and BUILD_QAD_SAMPLES.
   * - JointPlanner
     - Install OMPL and enable BUILD_OMPL_PLUGIN.
   * - Netem
     - On Linux, install iproute2, polkit, Python 3 and the Netem helper.
   * - OpenAL
     - Install the OpenAL development libraries on a UNIX-like system.
   * - PyTorch
     - Install LibTorch and set PYTORCH_DIR.
   * - SpotRL
     - Enabling BUILD_PYTORCH_PLUGIN also provides the Spot model.
   * - OpenXR
     - Use Linux with X11, OpenGL, GLX and OpenXR. The virtual headset also uses Monado.
   * - S3Client
     - Install AWS CLI v2.
   * - S3Sample1
     - Provide a separate storage service.
   * - ZBar
     - Install zbarimg on a UNIX-like system.
   * - Ally
     - Requires Linux.

Setup scripts
-----------------------------------------------------------------------------------

The ``misc/script/`` directory contains install-openal-dev.sh, install-libtorch.sh, install-openxr-ubuntu.sh, install-aws-cli-v2.sh and install-netem-helper.sh. Check the supported operating system and the changes each script makes. Ask your administrator to install the components you need.
