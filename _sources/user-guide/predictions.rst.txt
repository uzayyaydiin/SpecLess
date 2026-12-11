Prediction outputs
==================

Both classifiers return pandas DataFrames. The ``predict`` method
copies the input catalogue and appends the prediction fields.

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Field
     - Meaning
   * - ``specless_class``
     - Model-specific numerical class index.
   * - ``specless_label``
     - Predicted class name.
   * - ``p_elliptical, p_spiral``
     - Morphology class probabilities.
   * - ``p_seyfert, p_starburst, p_starforming, p_liner``
     - Activity class probabilities.
   * - ``confidence``
     - Maximum model class probability.

The ``predict_proba`` method returns the class probability columns
without the original catalogue columns, preserving the input index.

.. math::

   \hat{y} = \arg\max_k p_k, \qquad c = \max_k p_k.

Here :math:`p_k` is the model output for class :math:`k` and :math:`c`
is the returned confidence. Model probabilities are not automatically
calibrated astrophysical probabilities. Any threshold used to construct
a scientific sample should be validated on representative labelled data.
