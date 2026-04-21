.. index:: IconPreview, Finding icons in the desktop theme

IconPreview Plugin
=====================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Find an icon by its appearance and check whether the current theme provides it.

Set ``BUILD_ICON_PREVIEW_SAMPLE=ON`` when building Choreonoid. Required plugins include Body.

Finding icons in the desktop theme
-------------------------------------

#. Choose Tools - Icon Preview and locate the symbol in the list.
#. Hover over its button and read the tooltip.
#. Note the name and close the dialog.

.. figure:: images/IconPreview-flow.svg
   :align: center
   :alt: Looking up a theme icon

   Looking up a theme icon

.. list-table:: Icon list
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Image
     - The icon supplied by the current desktop theme.
   * - Tooltip
     - The name that identifies the icon.
   * - Button
     - A preview only. Clicking a save or delete symbol does not execute that action.

Operating notes
------------------

Check the tooltip even for blank entries. Icon availability and appearance vary by theme.


.. seealso::

   :doc:`/plugins/system-ui-plugin`
