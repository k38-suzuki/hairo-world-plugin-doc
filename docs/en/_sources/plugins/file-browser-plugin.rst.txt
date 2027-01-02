.. index:: FileBrowser, Opening projects and files

FileBrowser Plugin
=====================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Browse files beside a project. You can bookmark folders independently of projects.

Required plugins include Body.

Opening projects and files
-----------------------------

This example uses **Tank.cnoid**. Open File Browser from View - Show View.

#. Click Project to display the folder containing Tank.cnoid.
#. Double-click a folder to enter it. Type ``Tank`` in the filter field.
#. Double-click a file and check its name and parent in the item tree.
#. Click the star to bookmark a folder you use often.

.. figure:: images/FileBrowserView.png
   :align: center
   :alt: Navigation buttons, path and filter in the File Browser

   Navigation buttons, path and filter in the File Browser

Folder navigation and filtering in the File Browser view
--------------------------------------------------------------------------------------------

.. list-table:: Folder navigation and filtering in the File Browser view
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Up
     - Go to the parent folder.
   * - Home
     - Go to your home directory.
   * - Project
     - Go to the folder containing the current project.
   * - Follow Project
     - Change folders when a project opens. Turn off to keep the current folder.
   * - Folder path
     - Enter a path and press Enter.
   * - Folder favorites
     - Jump to a saved location. Removing the bookmark leaves the files intact.
   * - File filter
     - Limits the displayed names. Clear it to see all files.

Recent and favorite projects in the File menu
--------------------------------------------------------------------------------------------

.. list-table:: Recent and favorite projects in the File menu
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Recent projects
     - Reopen up to ten projects from File. Clear History empties this list.
   * - Favorites
     - Use File to add the current project, reopen a favorite or remove its entry.

Enabling drag and drop in File Browser options
--------------------------------------------------------------------------------------------

Enable Options - File Browser - Load Dropped File. It is off by default. Drag a file from the desktop file manager. Loaders are tried in the order point cloud, scene and body. Save your changes before opening another project.

.. list-table:: Loading from the File Browser view or dropping files on the main window
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Open from File Browser
     - Ordinary items are checked and placed at the root. Unsupported files open in the associated system application.
   * - Drop on the window
     - The destination is the selected world, the first world or the root, in that order. Point clouds use a point size of 8.
   * - Open a project
     - Opening a .cnoid file in the browser starts closing the current project. Dropping it loads its contents into the current project.

Opening the containing folder
------------------------------------------------------------

#. Load a body file. For example, load ``Sign.body`` as described in :doc:`/plugins/display-plugin`.
#. Right-click Sign in the item tree and choose Open Containing Folder.
#. The file manager opens the folder containing ``Sign.body``.

.. figure:: images/OpenContainingFolder.svg
   :align: center
   :alt: Choose Open Containing Folder on Sign to locate Sign.body

   Opening the model folder

The command appears only for items with a file path.

.. seealso::

   :doc:`/plugins/system-ui-plugin`, :doc:`/plugins/body-edit-plugin`
