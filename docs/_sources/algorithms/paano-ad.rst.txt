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
     - PaAno `(Park and Kang, ICLR 2026) <https://arxiv.org/abs/2602.01359>`__
   * - Task
     - Time series anomaly detection
   * - Data
     - Univariate and multivariate time series
   * - Training
     - Semi-supervised (trained on normal data, without anomaly labels)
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

   <div class="model-diagram">
   <svg class="model-diagram-svg" viewBox="24 12 636 242" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="PaAno training and inference. Two rows share one encoder. In training, normal data is split into patches and encoded into normal embeddings, which are stored in the memory bank. In inference, new data is split into patches and encoded into new embeddings. The anomaly score is the cosine distance between the new embeddings and the normal embeddings. The encoder and the memory bank are produced by training and saved in the model artifacts.">
     <!-- Training row -->
     <text class="md-caption" x="24" y="24">TRAINING</text>

     <rect class="md-item" x="24" y="38" width="96" height="56" rx="8"/>
     <text class="md-title" x="72" y="57">Normal data</text>
     <text class="md-sub" x="72" y="76">No anomalies</text>

     <path class="md-arrow" d="M126 66 H141 M136.5 61.5 L141 66 L136.5 70.5"/>

     <rect class="md-item" x="148" y="38" width="76" height="56" rx="8"/>
     <text class="md-title" x="186" y="66">Patches</text>

     <path class="md-arrow" d="M230 66 H245 M240.5 61.5 L245 66 L240.5 70.5"/>

     <!-- Encoder: shared by the two rows -->
     <rect class="md-artifact" x="252.5" y="38.5" width="79" height="175" rx="8"/>
     <text class="md-artifact-title" x="292" y="117">Encoder</text>
     <text class="md-artifact-sub" x="292" y="136">1D CNN</text>

     <path class="md-arrow" d="M338 66 H353 M348.5 61.5 L353 66 L348.5 70.5"/>

     <rect class="md-artifact" x="360.5" y="38.5" width="149" height="55" rx="8"/>
     <text class="md-artifact-title" x="435" y="57">Normal embeddings</text>
     <text class="md-artifact-sub" x="435" y="76">Memory bank</text>

     <!-- Inference row -->
     <text class="md-caption" x="24" y="144">INFERENCE</text>

     <rect class="md-item" x="24" y="158" width="96" height="56" rx="8"/>
     <text class="md-title" x="72" y="177">New data</text>
     <text class="md-sub" x="72" y="196">To be scored</text>

     <path class="md-arrow" d="M126 186 H141 M136.5 181.5 L141 186 L136.5 190.5"/>

     <rect class="md-item" x="148" y="158" width="76" height="56" rx="8"/>
     <text class="md-title" x="186" y="186">Patches</text>

     <path class="md-arrow" d="M230 186 H245 M240.5 181.5 L245 186 L240.5 190.5"/>
     <path class="md-arrow" d="M338 186 H353 M348.5 181.5 L353 186 L348.5 190.5"/>

     <rect class="md-item" x="360" y="158" width="150" height="56" rx="8"/>
     <text class="md-title" x="435" y="186">New embeddings</text>

     <!-- Both sets of embeddings go into the anomaly score -->
     <path class="md-arrow" d="M516 66 H589 Q595 66 595 72 V91 M590.5 86.5 L595 91 L599.5 86.5"/>
     <path class="md-arrow" d="M516 186 H589 Q595 186 595 180 V161 M590.5 165.5 L595 161 L599.5 165.5"/>

     <rect class="md-item" x="530" y="98" width="130" height="56" rx="8"/>
     <text class="md-title" x="595" y="117">Anomaly score</text>
     <text class="md-sub" x="595" y="136">Cosine distance</text>

     <!-- Legend -->
     <rect class="md-artifact" x="24.5" y="236.5" width="13" height="13" rx="3"/>
     <text class="md-legend" x="46" y="243">Produced by training and saved in the model artifacts</text>
   </svg>
   </div>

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

Limitations
-----------

- The training data is assumed to be normal. Patterns that are present in the training data are not reported as anomalies in new data.
- A model applies only to the time series it was trained on. It cannot be used to score other time series.
- The model does not adapt after training. If the normal behavior of the time series changes, the new behavior is scored as anomalous until a new model is trained.
- For a multivariate time series, the score does not indicate which variables are anomalous.
- The score is a distance and not a probability. Its scale depends on the model, so a threshold chosen for one model does not apply to another.
- This implementation has not been evaluated on public benchmarks; the results reported in the paper were obtained with the authors' implementation.
