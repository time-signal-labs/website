:layout: page

Algorithms
==========

.. The catalogue of algorithms: a list-table with the class "algorithm-list",
   one row per algorithm and three columns. The first column has the name,
   linked to the page of the algorithm, and under it one sentence saying what
   the algorithm does. To add an algorithm, add its page (as algorithms/paano-ad.rst),
   a row here, and the page to the toctree at the end of this file. Styled in
   static/custom.css (see "Algorithm catalogue").

.. list-table::
   :class: algorithm-list
   :header-rows: 1
   :widths: 50 25 25

   * - Algorithm
     - Method
     - Data
   * - :doc:`PaAno Time Series Anomaly Detection <algorithms/paano-ad>`

       Detects anomalies by comparing the embeddings of time series subsequences with those learned from normal data during training.
     - PaAno (ICLR 2026)
     - Univariate and multivariate

.. toctree::
    :hidden:

    algorithms/paano-ad
