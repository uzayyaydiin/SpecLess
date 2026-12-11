Photometric input
=================

Supported domains
-----------------

.. list-table::
   :header-rows: 1
   :widths: 20 25 40 15

   * - Task
     - Survey key
     - Input photometry
     - Features
   * - Morphology
     - ``kids``
     - KiDS + VIKING: u, g, r, i, Z, Y, J, H, Ks
     - 45
   * - Activity
     - ``desi``
     - DESI Legacy: g, r, z, W1, W2, W3 and uncertainties
     - 27
   * - Morphology
     - ``sdss``
     - SDSS + AllWISE: u, g, r, i, z, W1, W2
     - 28
   * - Activity
     - ``sdss``
     - SDSS + AllWISE: u, g, r, i, z, W1, W2, W3
     - 36

Catalogue preparation
---------------------

Column names are case-sensitive. Input values must be numeric and finite.
The model rejects missing required columns and NaN values. Inspect
``model.required_columns`` before inference.

Catalogue cross-matching, photometric quality cuts, magnitude-system
conversions and Galactic extinction corrections must be performed
upstream, as appropriate to the training representation. Matching
column names does not ensure photometric equivalence between surveys.

Feature construction
--------------------

For a set of :math:`n` magnitude measurements, the package constructs
pairwise colours internally:

.. math::

   C_{ij} = m_i - m_j, \qquad i < j.

The resulting number of colours is :math:`n(n-1)/2`. The DESI activity
estimator additionally uses six magnitude uncertainties. Users supply
the base measurements, not a precomputed feature matrix.

The packaged metadata contain the exact ordered features for each model.
