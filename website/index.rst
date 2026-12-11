SpecLess
========

.. rst-class:: specless-kicker

   Scientific Python software · Extragalactic astronomy

.. rst-class:: specless-intro

   SpecLess is an open-source Python package for survey-specific machine
   learning classification of galaxy morphology and activity using
   multiwavelength catalogue photometry. The distributed estimators operate
   without spectroscopy at inference time.

The package supports four pretrained XGBoost estimators across the
KiDS + VIKING, DESI Legacy Surveys and SDSS + AllWISE photometric domains.

.. code-block:: bash

   python -m pip install specless-astro==0.3.0

.. grid:: 1 1 2 2
   :gutter: 3

   .. grid-item-card:: Getting started
      :link: getting-started/index
      :link-type: doc

      Installation, catalogue preparation and your first prediction.

   .. grid-item-card:: User guide
      :link: user-guide/index
      :link-type: doc

      Survey-specific models, exact input schemas and prediction interpretation.

   .. grid-item-card:: API reference
      :link: api/index
      :link-type: doc

      Public Python interfaces generated from the package source.

   .. grid-item-card:: Scientific validation
      :link: science/index
      :link-type: doc

      Native test performance, transferability, limitations and reproducibility.

Research components
-------------------

.. grid:: 1 1 2 2
   :gutter: 3

   .. grid-item-card:: Galaxy morphology

      MODEL 1 · Elliptical and spiral galaxies

      Nine-band optical and near-infrared photometry with KiDS + VIKING,
      alongside the SDSS + AllWISE estimator.

      +++

      :doc:`Morphology models <user-guide/morphology>`

   .. grid-item-card:: Galaxy activity

      MODEL 2 · Star-forming, starburst, Seyfert and LINER galaxies

      Dedicated DESI Legacy Surveys optical and mid-infrared estimator,
      alongside the SDSS + AllWISE estimator.

      +++

      :doc:`Activity models <user-guide/activity>`

Research context
----------------

SpecLess addresses catalogue-level inference for large imaging surveys
where representative spectroscopic reference data are limited.
Scientific use requires careful photometric preparation and validation
in the target observational domain. See the
`research preprint <https://arxiv.org/abs/2610.31545>`_ and :doc:`citation/index`.

.. toctree::
   :hidden:
   :maxdepth: 2

   getting-started/index
   user-guide/index
   api/index
   science/index
   citation/index
