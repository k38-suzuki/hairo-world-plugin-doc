.. index:: S3Sample1, Transferring a file to and from local storage

S3Sample1 Plugin
===================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Send a test file to a local service and retrieve a copy in another directory.

Set ``BUILD_S3_CLIENT_PLUGIN=ON`` when building Choreonoid. Required plugins include S3Client.

Transferring a file to and from local storage
------------------------------------------------

Use Upload file to S3 and Download file from S3 in the Tools menu.

#. Confirm the local service and bucket with the administrator. The service must be running separately.
#. Create a text file approved for transfer. Choose Upload file to S3 and select it.
#. Note the saved object key shown in the Message View.
#. Choose Download file from S3. Select the same key, save in another directory and compare the contents.

.. figure:: images/S3Sample1-flow.svg
   :align: center
   :alt: Checking a round trip through local storage

   Checking a round trip through local storage

.. list-table:: Sample settings
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Endpoint
     - Fixed to 127.0.0.1 on port 19010.
   * - Bucket
     - choreonoid-s3-demo. The sample has fixed connection and authentication settings.
   * - Stored name
     - The key begins with files/ followed by an identifier and the original file name. Compare identifiers for duplicate names.
   * - Download
     - Select a key from the list and specify a destination in the save dialog.

Operating notes
------------------

A successful empty listing means there are no objects to display. If the connection fails, check the service, port, authentication and CLI. Keep production data out of this example.


.. seealso::

   :doc:`/plugins/s3-client-plugin`, :doc:`/plugins/file-browser-plugin`
