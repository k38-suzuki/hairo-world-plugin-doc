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
   * - BUILD_VISUAL_MARKER_PLUGIN
     - Display QR codes and ArUco markers. Requires OpenCV.
   * - BUILD_WRS_SESSION_EXTENSION_PLUGIN
     - Save marker lists with session data. Requires VisualMarker.
   * - BUILD_PYTHON_EXTENSION_PLUGIN
     - Build PythonTank. Requires ENABLE_PYTHON and nanobind.
   * - BUILD_NARREC_SAMPLES
     - Provides MockupStairs and RobotTestPool. Off by default.
   * - BUILD_SCENE_EFFECTS_PLUGIN
     - Builds the scene effects required by the WRS packages.
   * - BUILD_WRS2018
     - Enables a prerequisite shared by the two competition packages.

Locating a plugin
-----------------------------------------------------------------------------------

Check the Message View for plugin loading messages at startup. Body Generator appears in the Tools menu, for example, while Device Tuner is available when you right-click a body.

Building from source
-----------------------------------------------------------------------------------

The commands below assume an Ubuntu system ready to build Choreonoid. Place the plugin collection in ``ext/hairo-world-plugin`` and run the commands from the Choreonoid source directory. You only need to do this when building or updating the software.

.. code-block:: bash

   cmake -S . -B build -DENABLE_GUI=ON -DENABLE_GETTEXT=ON -DBUILD_HAIRO_WORLD_PLUGIN=ON -DBUILD_GL_VISION_SIMULATOR_PLUGIN=ON -DBUILD_SIMPLE_CONTROLLER_SAMPLES=ON
   cmake --build build -j4
   build/bin/choreonoid sample/SimpleController/Tank.cnoid

.. note::

   To include an optional feature, add its switch to the CMake command in the form ``-DNAME=ON`` and rebuild. Install the required libraries first. Building a single plugin target may leave out the models and controllers needed by the project.

Setup scripts
----------------------

Run the commands you need from the ``misc/script/`` directory of the plugin collection.

.. list-table:: Setup scripts by feature
   :header-rows: 1
   :widths: 38 62

   * - Command
     - Purpose
   * - ``./install-openal-dev.sh``
     - Install the OpenAL and ALUT development libraries.
   * - ``./install-opencv-dev.sh``
     - Install the OpenCV development packages for VisualMarker (libopencv-dev and libopencv-contrib-dev).
   * - ``./install-libtorch.sh``
     - Set up LibTorch for PyTorch.
   * - ``./install-aws-cli-v2.sh``
     - Install AWS CLI v2 for S3Client.
   * - ``./install-rustfs.sh``
     - Install RustFS as a local storage server for S3Sample1.
   * - ``./install-netem-helper.sh``
     - Install the helper that Netem uses to change network conditions. This requires administrator privileges.
