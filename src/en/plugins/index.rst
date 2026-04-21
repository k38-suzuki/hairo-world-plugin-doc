Plugins
====================

HAIROWorld extends Choreonoid with tools for modelling work sites, operating robots remotely and examining their motion. This chapter groups plugins by task. See :doc:`/samples/index` for the plugins distributed as examples.

.. contents:: Contents
   :local:
   :depth: 1

Plugin basics
------------------------------

Enabling plugins
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When configuring Choreonoid with CMake, leave ``BUILD_HAIRO_WORLD_PLUGIN`` set to **ON**. This is the default.

Some plugins have their own switches. For example, to play sounds with OpenAL, install the OpenAL development library and set ``BUILD_OPEN_AL_PLUGIN`` to **ON** before building. See the plugin tables in :doc:`/install/index` and the individual plugin pages for build options and prerequisites.

Where Choreonoid looks for plugins
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Choreonoid loads plugins from its plugin directory at startup. For example, an Ubuntu build places the CFD plugin in ``lib/choreonoid-x.y`` under the build directory as ``libCnoidCFDPlugin.so``. The numbers in place of ``x.y`` identify the Choreonoid version.

Check the Message view at startup. If a plugin is missing, look for its file in the plugin directory of the copy of Choreonoid you launched. Check the messages for errors loading required libraries or other plugins.

.. note::

   Turning a build option **OFF** and installing again can leave an earlier plugin file in place. If the plugin still loads, check the installation directory.

Models and work environments
------------------------------------------------------------

Create models of stairs and pipes and place them in a robot’s work area. For a competition, set up checkpoints and scores or load the course and robots for a particular mission.

.. toctree::
   :maxdepth: 1

   body-generator-plugin
   world-edit-plugin
   simple-collider-plugin
   task-edit-plugin
   wrs-util-plugin

Simulation plugins
------------------------------------------------------------

Simulate forces exerted by air or water, or try controlling a robot remotely over a network with delays.

.. toctree::
   :maxdepth: 1

   cfd-plugin
   netem-plugin

Robot operation and control
------------------------------------------------------------

Assign actions to gamepad buttons or use a trained model to control a robot.

.. toctree::
   :maxdepth: 1

   joystick-adapter-plugin
   joystick-action-plugin
   pytorch-plugin

Recording, replay and evaluation
------------------------------------------------------------

Record a run, replay it alongside another run or count contacts with obstacles.

.. toctree::
   :maxdepth: 1

   motion-capture-plugin
   motion-replay-plugin
   body-contact-plugin

Cameras, images and sound
------------------------------------------------------------

Add noise or distortion to camera images, follow a robot with an external camera or play contact sounds.

.. toctree::
   :maxdepth: 1

   vfx-plugin
   tpv-camera-plugin
   openal-plugin

Workspace and resource monitoring
------------------------------------------------------------

Save view layouts and monitor processor load and memory usage during a simulation.

.. toctree::
   :maxdepth: 1

   system-ui-plugin
   resource-monitor-plugin

File management
------------------------------------------------------------

Use the file browser to find and open projects.

.. toctree::
   :maxdepth: 1

   file-browser-plugin

Device settings
------------------------------------------------------------

Specify the position and orientation of devices such as rotors and thrusters in the body file. You can also set thrust limits, battery capacity and other device parameters.

.. toctree::
   :maxdepth: 1

   /devices/index
