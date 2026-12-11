Model 1: Galaxy morphology
==========================

The morphology component distinguishes elliptical and spiral galaxies
using catalogue photometry. Reference morphological labels originate
from Galaxy Zoo classifications. The classifier does not use images
directly at inference time.

KiDS + VIKING
-------------

.. code-block:: python

   from specless_astro import MorphologyClassifier

   model = MorphologyClassifier(survey="kids")

The required nine magnitudes are ``u, g, r, i, Z, Y, J, H, Ks``.
Together with 36 pairwise colours they form a 45-dimensional feature vector.

The distributed model metadata record 13,073 training and 3,269 test objects.

`KiDS + VIKING model metadata <https://github.com/uzayyaydiin/SpecLess/blob/main/src/specless_astro/resources/morphology/kids/metadata.json>`_

SDSS + AllWISE
--------------

Select ``survey="sdss"`` for the SDSS optical and AllWISE mid-infrared
model. The seven required magnitudes are ``u, g, r, i, z, W1, W2``.
The 21 internally generated colours yield 28 features.

`SDSS morphology metadata <https://github.com/uzayyaydiin/SpecLess/blob/main/src/specless_astro/resources/morphology/sdss/metadata.json>`_

Class mapping and limitations
-----------------------------

Both estimators use ``0 = Elliptical`` and ``1 = Spiral``. The task
does not separately distinguish lenticular, irregular, merging or
morphologically disturbed systems. Out-of-distribution objects may
still receive one of the two supported labels.
