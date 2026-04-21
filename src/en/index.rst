HAIROWorld Plugin Manual
===================================================================================

Introduction
------------------

The Japan Atomic Energy Agency (JAEA) developed the HAIROWorld plugins for Choreonoid to support research on robots for nuclear decommissioning. The plugins use simplified models to simulate work environments and remote operating conditions.

Most examples use **Tank.cnoid**, supplied with Choreonoid, to show how to position a robot, set up a simulation and record its motion.

This 33-second video introduces the main features of HAIROWorldPlugin. It has English on-screen text and no audio.

.. raw:: html

   <video controls playsinline preload="none" width="1280" style="max-width: 100%; height: auto;"
          aria-label="Introduction to HAIROWorldPlugin" poster="../media/hairoworld-intro-en.jpg">
     <source src="../media/hairoworld-intro-en.webm" type="video/webm">
     <a href="../media/hairoworld-intro-en.webm">Introduction to HAIROWorldPlugin (WebM)</a>
   </video>

System requirements
~~~~~~~~~~~~~~~~~~~~~~~~~~

HAIROWorld development follows the development version of Choreonoid. We tested this revision with the development build of Choreonoid 2.6.0. The target operating systems are **Ubuntu 22.04 LTS** and **Ubuntu 24.04 LTS**.

Other operating systems, distributions, versions and architectures are outside the scope of support. A successful build on another Ubuntu derivative does not guarantee that the plugins will run correctly. Operation in virtual machines such as VMware and VirtualBox is also not guaranteed.

Disclaimer
------------------

Use the HAIROWorld plugins at your own risk. The Japan Atomic Energy Agency (JAEA) accepts no liability for problems, losses or damage arising from their use.

Getting started
-----------------------------------------------------------------------------------

Paths in the plugin collection are relative to ``ext/hairo-world-plugin`` unless otherwise noted. See :doc:`/install/index` for setup instructions and :doc:`/plugins/index` to browse by task.

.. toctree::
   :maxdepth: 1

   about/index
   install/index

Plugins and tutorial
-------------------------

.. toctree::
   :maxdepth: 1

   plugins/index
   samples/index
   simulation/drone-tutorial/index

World Robot Summit
---------------------------------------

.. toctree::
   :maxdepth: 1

   world-robot-summit/pre-competition
   world-robot-summit/wrs-2025
   world-robot-summit/archives

Reference
-----------------------------------------------------------------------------------

.. toctree::
   :maxdepth: 1

   references/index
   update/index

:ref:`genindex` · :ref:`search` · `Choreonoid development manual <https://choreonoid.org/en/manuals/latest/index.html>`__
