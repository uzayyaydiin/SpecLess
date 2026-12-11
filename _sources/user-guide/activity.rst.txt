Model 2: Galaxy activity
========================

The activity component predicts membership in four classes:
star-forming, starburst, Seyfert and LINER. Spectroscopic information
defines the reference classes during model development but is not
required at inference time.

DESI Legacy Surveys
-------------------

.. code-block:: python

   from specless_astro import ActivityClassifier

   model = ActivityClassifier(survey="desi")

This estimator uses six magnitudes, their six magnitude uncertainties and
15 pairwise colours, for a total of 27 features.

Required columns
~~~~~~~~~~~~~~~~

.. code-block:: text

   mag0_g       mag_err0_g
   mag0_r       mag_err0_r
   mag0_z       mag_err0_z
   mag0_w1      mag_err0_w1
   mag0_w2      mag_err0_w2
   mag0_w3      mag_err0_w3

The packaged metadata record a science sample of 79,827 objects, with
55,878 training, 11,974 validation and 11,975 test objects.

`DESI activity metadata <https://github.com/uzayyaydiin/SpecLess/blob/main/src/specless_astro/resources/activity/desi/metadata.json>`_

SDSS + AllWISE
--------------

Select ``survey="sdss"`` for the SDSS and AllWISE estimator. It requires
``u, g, r, i, z, W1, W2, W3``. The eight magnitudes and 28 colours
yield 36 features.

`SDSS activity metadata <https://github.com/uzayyaydiin/SpecLess/blob/main/src/specless_astro/resources/activity/sdss/metadata.json>`_

Class mappings
--------------

.. list-table::
   :header-rows: 1

   * - Integer
     - SDSS + AllWISE
     - DESI Legacy
   * - 0
     - SEYFERT
     - STARFORMING
   * - 1
     - STARBURST
     - STARBURST
   * - 2
     - STARFORMING
     - SEYFERT
   * - 3
     - LINER
     - LINER

.. warning::

   Numeric activity class indices differ between the survey models.
   Use the class names or the metadata returned by ``model.info()``.

Physical interpretation
-----------------------

Photometric activity predictions are statistical estimates, not
spectroscopic classifications or direct measurements of physical
parameters. In particular, a LINER-like label does not uniquely identify
AGN ionisation, and a starburst label is not a direct estimate of the
star formation rate.
