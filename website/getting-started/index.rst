Getting started
===============

Installation
------------

SpecLess v0.3.0 requires Python 3.10 or later. A dedicated environment
is recommended; model artifacts are packaged with the software.

.. code-block:: bash

   python -m venv .venv
   source .venv/bin/activate
   python -m pip install specless-astro==0.3.0

On Windows:

.. code-block:: powershell

   python -m venv .venv
   .venv\Scripts\python.exe -m pip install specless-astro==0.3.0

Verify the installation:

.. code-block:: bash

   python -m pip show specless-astro

Morphology with KiDS + VIKING
-----------------------------

.. code-block:: python

   import pandas as pd
   from specless_astro import MorphologyClassifier

   model = MorphologyClassifier(survey="kids")
   print(model.required_columns)
   catalogue = pd.read_csv("kids_viking_prepared.csv")
   predictions = model.predict(catalogue)
   predictions.to_csv("morphology_predictions.csv", index=False)

Activity with DESI Legacy Surveys
---------------------------------

.. code-block:: python

   import pandas as pd
   from specless_astro import ActivityClassifier

   model = ActivityClassifier(survey="desi")
   print(model.required_columns)
   catalogue = pd.read_csv("desi_prepared.csv")
   predictions = model.predict(catalogue)
   predictions.to_csv("activity_predictions.csv", index=False)

.. important::

   The examples assume that input catalogues have already been prepared
   according to the model's photometric representation. SpecLess does not
   cross-match surveys, correct extinction or convert fluxes automatically.

See :doc:`../user-guide/photometry` for the exact input requirements and
:doc:`../api/index` for the public interface.
