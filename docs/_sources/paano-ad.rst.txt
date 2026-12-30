:layout: page

.. Model card of one algorithm, linked from the Algorithms page
   (algorithms.rst). Its sections are those of a model card, without
   evaluation results: the model details (a facts table and a description
   with a diagram), the intended use, the training, the input and output
   formats with sample charts, and the limitations. The facts table is a
   list-table with the class "model-facts" and two columns (field, value).
   The classes are styled in static/custom.css (see "Algorithm pages").

.. rst-class:: page-back

:doc:`Algorithms <algorithms>`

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

.. Same text as "Model description" in the README of the paano-ad repository.

PaAno detects anomalies by comparing short windows of the time series, called *patches*. Each patch is mapped to an embedding vector by a convolutional encoder.
The encoder is trained on normal data (i.e. without anomalies). After the encoder has been trained, a representative set of the embeddings of the training data is stored in a *memory bank*.

At inference time, the encoder maps each patch of the new data (which can now include anomalies) to its embedding. The cosine distance between each of these embeddings and its nearest embeddings in the memory bank is then used as an anomaly score: the higher the score at a given time step, the more it deviates from the normal pattern learned during training.

.. Diagram: two rows that share one encoder, drawn as inline SVG so it uses
   the theme's colours in light and dark mode. It has one layout at every
   width: it scales with the page, so on phones the whole diagram shrinks to
   fit. Styled in static/custom.css (see "Model diagram").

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

.. From "Intended use" in the README of the paano-ad repository.

PaAno is designed for measurements that are recorded at regular intervals and repeat over time. Typical examples are sensor readings from industrial equipment and connected devices, and metrics collected from IT infrastructure, services and networks.
The algorithm is not intended for event-level data, or for data recorded at irregular intervals.

Model training
--------------

.. Summary of "Hyperparameters" and "Training" in the README of the paano-ad
   repository.

The algorithm does not include a trained model. A model is trained on your data with an Amazon SageMaker AI training job. The training data should contain only normal observations (i.e. without anomalies) and include at least 100 patches.

The training algorithm has four hyperparameters: ``patch_size``, ``batch_size``, ``learning_rate`` and ``iterations``. The patch size is the length of a patch in time steps, with a default of 96. It should span the shortest pattern that describes normal behavior, for example one full cycle of a periodic time series. The ranges and the defaults of the hyperparameters are listed in the `README <https://github.com/time-signal-labs/paano-ad#hyperparameters>`__ of the GitHub repository.

A training job runs on one CPU or GPU instance. It outputs the model artifacts, which contain the trained encoder and the memory bank.

Model input
-----------

.. Summary of "Data format" in the README of the paano-ad repository.

The algorithm accepts CSV data in long format with the columns ``time``, ``id`` and ``value``, where ``time`` is the timestamp of the observation, ``id`` is the identifier of the time series, and ``value`` is the measurement.

.. code-block:: text

   time,id,value
   2026-01-01T00:00:00Z,ts1,0.006287
   2026-01-01T00:01:00Z,ts1,0.172147
   2026-01-01T00:00:00Z,ts2,0.783459
   2026-01-01T00:01:00Z,ts2,0.776794

If the ``id`` column contains a single value, the data is a univariate time series. If it contains several values, they are the variables of one multivariate time series.

The timestamps must be equally spaced, without gaps or duplicates. In a multivariate time series, all the variables must have the same timestamps. The values must be finite numbers, and missing values are not accepted.

Training, batch transform and real-time inference use the same format. The supported timestamp formats and the validation rules are described in the `README <https://github.com/time-signal-labs/paano-ad#data-format>`__ of the GitHub repository.

Model output
------------

.. Summary of "Inference" in the README of the paano-ad repository.

The algorithm returns CSV data with the columns ``time``, ``id``, ``value`` and ``score``. The first three columns come from the input, and ``score`` is the output anomaly score.

For a univariate time series, each score refers to that time series. For a multivariate time series, each score refers to all the variables, so the rows with the same timestamp have the same score.

The scores are returned as they are, without any thresholding. The threshold can be calibrated based on the scores of a period of normal data that was not used for training, or tuned on labeled anomalies when these are available.

The charts below illustrate the model outputs on univariate and multivariate time series. The data is synthetic, and the shaded areas are the anomalies injected in it. The `sample data <https://github.com/time-signal-labs/paano-ad/tree/main/sample_data>`__ and the `sample outputs <https://github.com/time-signal-labs/paano-ad/tree/main/sample_output>`__ are in the GitHub repository.

.. The two charts are SVG fragments written by visualizations.py to the
   figures folder (see inline_svg.py), and included here as they are. They
   use the theme's colours, so they follow light and dark mode. Styled in
   static/custom.css (see "Model chart").

Univariate sample
~~~~~~~~~~~~~~~~~

The dataset contains one time series, ``ts1``, with six injected anomalies.

.. raw:: html
   :file: figures/paano-univariate-sample.svg

Multivariate sample
~~~~~~~~~~~~~~~~~~~

The dataset contains three time series, ``ts1``, ``ts2`` and ``ts3``, with five injected anomalies. Three of the anomalies affect all the time series, and the other two affect one or two of them: the shape change is in ``ts3`` only, and the phase lag is in ``ts1`` only.

.. raw:: html
   :file: figures/paano-multivariate-sample.svg

Limitations
-----------

.. From "Hyperparameters", "Training", "Inference" and "Data format" in the
   README of the paano-ad repository.

- The scores are not thresholded. The threshold that separates normal time steps from anomalies has to be chosen for each dataset.
- For a multivariate time series, the score does not indicate which variables are anomalous. To identify the anomalies in each time series separately, train one model on each of them as a univariate time series.
- A trained model can only be used on new observations of the time series it was trained on, with the same ``id`` values.
- The training data is assumed to be normal. Patterns that are present in the training data are not reported as anomalies in new data.
- Data with missing values, gaps or irregular timestamps is not accepted, and causes the training job or the inference request to fail.
- Hyperparameter tuning jobs are not supported. Training runs on a single instance and, on a GPU instance, on a single GPU.
