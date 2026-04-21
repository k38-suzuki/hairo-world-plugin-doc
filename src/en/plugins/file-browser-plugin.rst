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

.. list-table:: Navigation and bookmarks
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
   * - Recent projects
     - Reopen up to ten projects from File. Clear History empties this list.
   * - Favorites
     - Use File to add the current project, reopen a favorite or remove its entry.

Dropping files
-----------------

Enable Options - Main Window - Load Dropped File. It is off by default. Drag a file from the desktop file manager. Loaders are tried in the order point cloud, scene and body. Save your changes before opening another project.

.. list-table:: Where the file is loaded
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

Operating notes
------------------

Check the filter and path if the list is empty. Reopen moved projects and bookmark their new locations. An unsaved project has no folder to visit.


.. seealso::

   :doc:`/plugins/system-ui-plugin`, :doc:`/plugins/body-generator-plugin`
