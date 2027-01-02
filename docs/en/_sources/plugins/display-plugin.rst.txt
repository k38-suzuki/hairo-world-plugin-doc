.. index:: Display, TextDisplay, Message board

Display Plugin
============================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------

Attach a text panel to a link in a body model. You can place a sign at a gate or show the operating state of a moving robot. The panel follows the position and orientation of its link.

Required plugins include Body. Display builds automatically when ``BUILD_HAIRO_WORLD_PLUGIN`` is **ON**. There is no separate build option.

.. figure:: images/TextDisplay.png
   :align: center
   :alt: A sign showing the gate name, opening status, time and a traffic message

   A sign with several TextDisplay devices. The top line uses normal text and the other two use dot matrix characters.

Placing a sign
------------------------------------------------------------

Save the following as ``Sign.body``. The center of the panel is 1 m above the ground and its front faces the negative Y direction.

.. code-block:: yaml

   format: ChoreonoidBody
   format_version: 2.0
   name: Sign
   links:
     -
       name: Base
       joint_type: fixed
       elements:
         -
           type: TextDisplay
           name: Panel
           translation: [ 0, 0, 1 ]
           rotation: [ 1, 0, 0, 90 ]
           text: "GATE OPEN"
           columns: 9
           color: [ 0, 1, 0 ]
           display_type: dot_matrix
           display_mode: steady

#. Select the World item and load ``Sign.body`` from File - Load - Body.
#. Check Sign in the item tree. View the panel from the negative Y side in the Scene View. You should see “GATE OPEN” in green on a black background.
#. To attach a panel to an existing robot, add just the TextDisplay entry to the link's ``elements`` list. Adjust its position and orientation.

Blinking and scrolling
------------------------------------------------------------

Stop the simulation and replace ``display_mode: steady`` in the example with these two lines. Save and reload the body, add an AIST Simulator under the World item and start the simulation.

.. code-block:: yaml

   display_mode: blink
   blink_interval: 0.5

The text alternates between visible and hidden every 0.5 seconds. Blinking and scrolling follow simulation time. The display stays still before the simulation starts and while it is paused.

Now replace those two lines with the following three lines and repeat the procedure.

.. code-block:: yaml

   display_mode: scroll
   scroll_direction: up
   scroll_interval: 0.05

The text moves from bottom to top. Use ``down`` for top to bottom, or ``left`` or ``right`` for horizontal scrolling. The distance per step differs between vertical and horizontal scrolling. See :ref:`text-display`.

Display device settings in the body file
--------------------------------------------------------------------------------------------

Add a node with ``type: TextDisplay`` to the ``elements`` list of the link that carries the panel. See :ref:`device-common-fields` for the mounting position and orientation.

.. index:: TextDisplay

.. _text-display:

TextDisplay device settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Mounts a single-line panel on a link. The device origin is at the center of the panel. Its front faces local +Z and its top points toward +Y.

.. list-table:: TextDisplay device fields
   :header-rows: 1
   :widths: 26 22 52

   * - Field
     - Default
     - Description
   * - ``on``
     - ``true``
     - Switches the text on or off. The panel stays visible.
   * - ``text``
     - ``""``
     - Up to 64 printable ASCII characters including spaces. Line breaks and Japanese characters are unsupported.
   * - ``text_height``
     - ``0.1``
     - Character height in meters. Must be positive.
   * - ``columns``
     - ``16``
     - Number of columns, an integer from 1 to 64. This and the character height determine the panel width.
   * - ``color``
     - ``[ 1, 1, 1 ]``
     - Text color as red, green and blue components from 0 to 1.
   * - ``background_color``
     - ``[ 0, 0, 0 ]``
     - Panel background in the same RGB format.
   * - ``display_type``
     - ``normal``
     - Use ``normal`` for regular text or ``dot_matrix`` for a grid of dots.
   * - ``display_mode``
     - ``steady``
     - Choose ``steady``, ``blink`` or ``scroll`` for continuous, blinking or scrolling text.
   * - ``blink_interval``
     - ``0.5``
     - Time in seconds between on and off transitions. Must be positive.
   * - ``scroll_interval``
     - ``0.2``
     - Time per scroll step in seconds. Must be positive.
   * - ``scroll_direction``
     - ``left``
     - Direction of travel. Choose ``left``, ``right``, ``up`` or ``down``.

Steady and blinking modes show only the first ``columns`` characters. Horizontal scrolling moves one character per step and inserts a panel-width gap before repeating. Vertical scrolling splits the text into lines of up to ``columns`` characters. Each line takes 32 steps to pass through the panel.

Changing the display from a controller
------------------------------------------------------------

Link the controller to ``CnoidDisplayPlugin`` and include ``<cnoid/TextDisplay>``. In a SimpleController, use ``io->body()->findDevice<cnoid::TextDisplay>("Panel")`` during initialization and check that the device was found. The following example uses the resulting device pointer, ``panel``, to signal that traffic must stop.

.. code-block:: cpp

   if(panel->setText("STOP")){
       panel->setColor(cnoid::Vector3(1, 0, 0));
       panel->setMode(cnoid::TextDisplay::Blink);
       panel->on(true);
       panel->notifyStateChange();
   }

.. seealso::

   :doc:`/plugins/world-edit-plugin`, :doc:`/plugins/file-browser-plugin`
