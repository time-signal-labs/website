:layout: page

.. rst-class:: page-back

:doc:`Algorithms </algorithms>`

PaAno Time Series Anomaly Detection
===================================

.. list-table::
   :class: model-facts
   :stub-columns: 1
   :widths: 30 70

   * - Method
     - PaAno (`Park and Kang, ICLR 2026 <https://doi.org/10.48550/arXiv.2602.01359>`__)
   * - Data
     - Univariate and multivariate time series
   * - Approach
     - Representation learning
   * - Training
     - Semi-supervised
   * - Framework
     - PyTorch 2.6
   * - Links
     - `AWS Marketplace <https://aws.amazon.com/marketplace/pp/prodview-krkvp7lkcxcya>`__,
       `GitHub <https://github.com/time-signal-labs/paano-ad>`__

Model description
-----------------

PaAno detects anomalies by comparing short windows of the time series, called *patches*. Each patch is mapped to an embedding vector by a convolutional encoder.
The encoder is trained on normal data (i.e. without anomalies). After the encoder has been trained, a representative set of the embeddings of the training data is stored in a *memory bank*.

At inference time, the encoder maps each patch of the new data (which can now include anomalies) to its embedding. The cosine distance between each of these embeddings and its nearest embeddings in the memory bank is then used as an anomaly score: the higher the score at a given time step, the more it deviates from the normal pattern learned during training.

.. raw:: html
   :file: ../figures/paano-diagram.svg

Intended use
------------

PaAno is designed for measurements that are recorded at regular intervals and repeat over time. Typical examples are sensor readings from industrial equipment and connected devices, and metrics collected from IT infrastructure, services and networks.
The algorithm is not intended for event-level data, or for data recorded at irregular intervals.

Model training
--------------

The algorithm does not include a trained model. A model is trained on your data with an Amazon SageMaker AI training job. The training data should contain only normal observations (i.e. without anomalies).

The training algorithm has four hyperparameters: ``patch_size``, ``batch_size``, ``learning_rate`` and ``iterations``. The patch size is the length of a patch in time steps. It should span the shortest pattern that describes normal behavior, for example one full cycle of a periodic time series. The ranges and the defaults of the hyperparameters are listed in the `README <https://github.com/time-signal-labs/paano-ad#hyperparameters>`__ of the GitHub repository.

A training job runs on one CPU or GPU instance. It outputs the model artifacts, which contain the trained encoder and the memory bank.

Model input
-----------

The algorithm accepts CSV data in long format with the columns ``time``, ``id`` and ``value``, where ``time`` is the timestamp of the observation, ``id`` is the identifier of the time series, and ``value`` is the measurement.

.. code-block:: text

   time,id,value
   2026-01-01T00:00:00Z,ts1,0.006287
   2026-01-01T00:01:00Z,ts1,0.172147
   2026-01-01T00:00:00Z,ts2,0.783459
   2026-01-01T00:01:00Z,ts2,0.776794

If the ``id`` column contains a single value, the data is a univariate time series. If it contains several values, they are the variables of one multivariate time series.

The timestamps must be equally spaced, without gaps or duplicates. In a multivariate time series, all the variables must have the same timestamps. The values must be finite numbers, and missing values are not accepted.

Training, batch transform and real-time inference use the same data format.
Training requires at least 100 patches, and inference requires at least one patch.

The supported timestamp formats and the data validation rules are described in the `README <https://github.com/time-signal-labs/paano-ad#data-format>`__ of the GitHub repository.

Model output
------------

The algorithm returns CSV data with the columns ``time``, ``id``, ``value`` and ``score``. The first three columns come from the input, and ``score`` is the output anomaly score.

In the univariate case, each score refers to the single time series in the dataset. In the multivariate case, each score refers to all the time series in the dataset. A separate model should be trained on each individual time series, treated as a univariate time series, when the time series are not related, or when the anomalies need to be identified separately in each of them.

The scores are returned as they are, without any thresholding. The threshold can be calibrated based on the scores of a period of normal data that was not used for training, or tuned on labeled anomalies when these are available.

The charts below illustrate the model outputs on univariate and multivariate time series. The data is synthetic, and the shaded areas are the anomalies injected in it. The `sample data <https://github.com/time-signal-labs/paano-ad/tree/main/sample_data>`__ and the `sample outputs <https://github.com/time-signal-labs/paano-ad/tree/main/sample_output>`__ are in the GitHub repository.

Univariate sample
~~~~~~~~~~~~~~~~~

The dataset contains one time series, ``ts1``, with six injected anomalies.

.. raw:: html
   :file: ../figures/paano-univariate-sample.svg

Multivariate sample
~~~~~~~~~~~~~~~~~~~

The dataset contains three time series, ``ts1``, ``ts2`` and ``ts3``, with five injected anomalies. Three of the anomalies affect all the time series, and the other two affect one or two of them: the shape change is in ``ts3`` only, and the phase lag is in ``ts1`` only.

.. raw:: html
   :file: ../figures/paano-multivariate-sample.svg

Key considerations
------------------

- The model does not forecast from a context window, so an anomaly does not distort the predictions of subsequent time steps, as can happen
  with forecasting-based methods. However, since the score of a time step is averaged over all the patches that contain it, an anomaly raises
  the scores of neighboring time steps.

- The model does not reconstruct the input; instead, it compares each patch with normal patches seen during training. It therefore avoids the failure mode of reconstruction-based methods, where a model that generalizes too well also reconstructs the anomalies, which then receive a low score and go undetected.

- Each patch is normalized to zero mean and unit variance before encoding, so level and amplitude changes that preserve the shape of the pattern within a patch can go undetected.

- The encoder and memory bank remain fixed after training, so normal behavior that is not represented in the training data will be scored as anomalous until the model is retrained.

References
-----------

- J\. Park and S. Kang, "PaAno: Patch-based representation learning for time-series anomaly detection," in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2026. `arXiv:2602.01359 <https://doi.org/10.48550/arXiv.2602.01359>`__.
