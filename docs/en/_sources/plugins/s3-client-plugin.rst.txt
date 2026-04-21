.. index:: S3Client, Preparing file transfers

S3Client Plugin
==================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------

S3 stores files as objects in containers called buckets. S3Client provides listing, upload and download operations for other plugins.

Set ``BUILD_S3_CLIENT_PLUGIN=ON`` when building Choreonoid.

Preparing file transfers
---------------------------

Use the interface of a client such as :doc:`/plugins/s3-sample1-plugin`. S3Client has no separate connection dialog.

#. Ask the administrator for the bucket name and connection details. For the local example, check the endpoint used by S3Sample1.
#. Run ``aws --version`` in a terminal to verify that AWS CLI v2 is available.
#. List the objects in the client. Start with a small test file approved for sharing and verify both transfer directions.

.. figure:: images/S3Client-flow.svg
   :align: center
   :alt: Selecting a file and checking the bucket

   Selecting a file and checking the bucket

.. list-table:: Connection and transfer settings
   :header-rows: 1
   :widths: 31 69

   * - Item
     - Description
   * - Endpoint
     - Use an HTTP or HTTPS URL without credentials, query or fragment.
   * - Region
     - Service region. Defaults to us-east-1 if omitted.
   * - Bucket
     - Name of the storage container.
   * - Key
     - Name identifying an object in the bucket.
   * - Authentication
     - Use settings authorized by the service owner. Keep credentials out of projects and teaching materials.
   * - File size
     - Maximum upload size is 5 GiB per file.
   * - Concurrent operations
     - Wait for each operation to finish before starting another.

Operating notes
------------------

If the CLI is missing, check PATH in the launch environment and .local/bin in your home directory. For retrieval failures, check endpoint, bucket, permissions and available local space.


.. seealso::

   :doc:`/plugins/s3-sample1-plugin`
