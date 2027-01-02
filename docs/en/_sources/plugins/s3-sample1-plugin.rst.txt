.. index:: S3Sample1, Transferring a file to and from local storage

S3Sample1 Plugin
===================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

Send a test file to a local service and retrieve a copy in another directory.

Set ``BUILD_S3_CLIENT_SAMPLES=ON`` when building Choreonoid. Required plugins include S3Client.

Transferring a file to and from local storage
------------------------------------------------

On Linux (x86_64 or aarch64), use RustFS as a local S3-compatible server. Prepare AWS CLI v2 as described in :doc:`/plugins/s3-client-plugin` and check that port 19010 is free. Run the following command from the root of the plugin collection.

.. code-block:: bash

   bash sample/S3/sample/run-s3-sample.sh

The script uses ``install-rustfs.sh`` and ``start-rustfs.sh`` in ``misc/script/`` to prepare and start RustFS. It creates the bucket if needed. When ``Bucket choreonoid-s3-demo is ready.`` appears, keep the terminal open during the following steps. Press Ctrl+C in that terminal when finished to stop the server.

#. Create a text file approved for transfer. Choose **Tools** - **Upload file to S3** and select it.
#. Note the saved object key shown in the Message View.
#. Choose **Tools** - **Download file from S3**. Select the same key, save in another directory and compare the contents.

.. figure:: images/S3Sample1-flow.svg
   :align: center
   :alt: Checking a round trip through local storage

   Checking a round trip through local storage

Fixed S3Sample1 endpoint and file transfers from the Tools menu
--------------------------------------------------------------------------------------------

.. list-table:: Fixed S3Sample1 endpoint and file transfers from the Tools menu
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

.. seealso::

   :doc:`/plugins/s3-client-plugin`, :doc:`/plugins/file-browser-plugin`
