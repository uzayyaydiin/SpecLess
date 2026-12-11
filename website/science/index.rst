Scientific validation
=====================

The results below refer to the distributed v0.3.0 estimators and
their documented native held-out test samples. The test populations
and feature representations differ; the scores do not constitute
a controlled ranking of survey quality.

Native performance
------------------

.. list-table::
   :header-rows: 1
   :widths: 28 14 19 19 20

   * - Model / domain
     - Test N
     - Accuracy
     - Balanced accuracy
     - Macro F1
   * - KiDS + VIKING morphology
     - 3,269
     - 0.9284
     - 0.9274
     - 0.9237
   * - DESI Legacy activity
     - 11,975
     - 0.7986
     - 0.7255
     - 0.7398
   * - SDSS + AllWISE morphology
     - 35,554
     - 0.9375
     - 0.9388
     - 0.9332
   * - SDSS + AllWISE activity
     - 16,931
     - 0.8217
     - 0.7865
     - 0.7637

Balanced accuracy is the mean class recall. Macro F1 is the
unweighted mean of the per-class F1 scores:

.. math::

   F_{1,\mathrm{macro}} =
   \frac{1}{K}\sum_{k=1}^{K}\frac{2P_kR_k}{P_k+R_k}.

The authoritative sources for the table are the distributed
`KiDS morphology <https://github.com/uzayyaydiin/SpecLess/blob/main/src/specless_astro/resources/morphology/kids/metadata.json>`_,
`DESI activity <https://github.com/uzayyaydiin/SpecLess/blob/main/src/specless_astro/resources/activity/desi/metadata.json>`_,
`SDSS morphology <https://github.com/uzayyaydiin/SpecLess/blob/main/src/specless_astro/resources/morphology/sdss/metadata.json>`_
and `SDSS activity <https://github.com/uzayyaydiin/SpecLess/blob/main/src/specless_astro/resources/activity/sdss/metadata.json>`_
metadata files.

.. toctree::
   :maxdepth: 2

   transfer
   reproducibility
