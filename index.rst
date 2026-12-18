:layout: landing

.. The part of the heading between asterisks goes on its own line, in grey.

.. rst-class:: hero

Anomaly detection algorithms *for time series data*
====================================================

.. rst-class:: hero-sub

Available on AWS Marketplace for Amazon SageMaker AI

.. raw:: html

   <p class="hero-cta"><a class="btn btn-primary" href="get-started.html">Get started<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg></a><a class="btn btn-secondary" href="https://aws.amazon.com/marketplace/seller-profile?id=seller-nkd47o2qbdvb2">AWS Marketplace<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 7h10v10"/><path d="M7 17 17 7"/></svg></a></p>

.. Illustration under the buttons: a seasonal time series with a sudden spike
   and a missing cycle. Illustrative data only, drawn by hand as SVG paths.

.. raw:: html

   <div class="hero-chart">
     <span class="hero-chart-plot">
     <svg class="hero-chart-svg" viewBox="0 0 760 200" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="hc-title hc-description">
       <title id="hc-title">Time series anomaly detection</title>
       <desc id="hc-description">Illustration: a seasonal time series with two detected anomalies, a sudden spike and a missing seasonal cycle. The dashed line shows the expected seasonal behavior.</desc>
       <defs>
         <linearGradient id="hc-area" x1="0" y1="0" x2="0" y2="1">
           <stop offset="0%" class="hc-area-stop" stop-opacity=".14"/>
           <stop offset="100%" class="hc-area-stop" stop-opacity="0"/>
         </linearGradient>
         <linearGradient id="hc-region" x1="0" y1="0" x2="0" y2="1">
           <stop offset="0%" class="hc-region-stop" stop-opacity=".025"/>
           <stop offset="100%" class="hc-region-stop" stop-opacity=".105"/>
         </linearGradient>
         <linearGradient id="hc-fade">
           <stop offset="0%" stop-color="white" stop-opacity="0"/>
           <stop offset="5%" stop-color="white"/>
           <stop offset="95%" stop-color="white"/>
           <stop offset="100%" stop-color="white" stop-opacity="0"/>
         </linearGradient>
         <mask id="hc-mask"><rect width="760" height="234" fill="url(#hc-fade)"/></mask>
         <path id="hc-series" d="M 0 139 C 9 126, 14 108, 22 100 S 32 82, 39 79 S 49 72, 56 74 S 65 73, 72 81 C 81 85, 86 101, 93 110 S 103 136, 111 144 S 122 164, 131 169 S 145 175, 153 172 S 166 161, 173 151 S 184 128, 191 116 S 202 93, 209 89 L 214 86 L 219 82 L 224 29 L 229 80 L 234 83 C 242 82, 249 93, 255 102 S 265 123, 272 135 S 283 155, 291 161 S 303 171, 312 170 S 325 164, 333 154 S 345 135, 352 122 S 362 95, 370 89 S 382 75, 390 76 S 403 72, 411 80 S 423 96, 430 107 S 440 132, 448 144 S 461 165, 470 170 L 477 172 L 484 169 L 491 172 L 498 170 L 505 173 L 512 171 L 519 172 L 526 168 L 533 171 L 540 170 L 547 172 L 554 169 L 561 171 L 568 170 L 575 173 L 582 170 L 589 171 L 596 168 L 603 170 L 610 169 L 617 172 L 624 169 L 631 170 C 640 168, 647 157, 654 146 S 665 124, 672 112 S 684 89, 692 84 S 704 74, 713 76 S 726 80, 733 89 S 745 106, 752 119 L 760 134"/>
       </defs>
       <g mask="url(#hc-mask)">
         <g class="hc-grid"><path d="M 0 52 H 760"/><path d="M 0 98 H 760"/><path d="M 0 144 H 760"/><path d="M 0 190 H 760"/></g>
         <rect x="470" y="52" width="161" height="138" rx="5" fill="url(#hc-region)"/>
         <g class="hc-boundary"><path d="M 470 52 V 190"/><path d="M 631 52 V 190"/></g>
         <path fill="url(#hc-area)" d="M 0 139 C 17 108, 29 75, 53 74 S 87 101, 105 134 S 128 175, 147 173 S 178 140, 193 114 S 213 80, 226 80 S 252 94, 270 132 S 296 171, 311 170 S 341 145, 353 120 S 375 76, 394 76 S 423 95, 439 131 S 461 170, 477 172 L 631 170 C 651 166, 663 125, 679 101 S 702 73, 715 76 S 743 102, 760 134 V 190 H 0 Z"/>
         <path class="hc-expected" d="M 470 170 C 488 171, 500 152, 513 124 S 535 76, 551 76 S 580 95, 593 123 S 614 170, 631 170"/>
         <use href="#hc-series" class="hc-line"/>
         <path class="hc-anomaly-line" d="M 470 170 L 477 172 484 169 491 172 498 170 L 505 173 512 171 519 172 526 168 L 533 171 540 170 547 172 554 169 L 561 171 568 170 575 173 582 170 L 589 171 596 168 603 170 610 169 L 617 172 624 169 631 170"/>
         <path class="hc-anomaly-line" d="M 219 82 L 224 29 L 229 80"/>
       </g>
       <circle class="hc-halo" cx="224" cy="29" r="12"/>
       <circle class="hc-ring" cx="224" cy="29" r="6"/>
       <circle class="hc-point" cx="224" cy="29" r="3.5"/>
       <circle class="hc-endpoint" cx="470" cy="170" r="3.5"/>
       <circle class="hc-endpoint" cx="631" cy="170" r="3.5"/>
     </svg>
     <span class="hero-chart-label hero-chart-label-spike" aria-hidden="true">Sudden spike</span>
     <span class="hero-chart-label hero-chart-label-cycle" aria-hidden="true">Missing cycle</span>
     </span>
     <p class="hero-chart-legend" aria-hidden="true"><span class="hc-item"><span class="hc-key hc-key-line"></span>Time series</span><span class="hc-item"><span class="hc-key hc-key-anomalies"></span>Detected anomalies</span></p>
   </div>

.. The three steps to use the software, in three columns under the title.

.. rst-class:: home-section home-section-steps

How it works
------------

.. raw:: html

   <ol class="home-steps">
     <li><span class="home-step-number" aria-hidden="true">01</span><h3>Subscribe to an algorithm</h3>
         <p>
         Subscribe to an algorithm on AWS Marketplace.
      </p>
     </li>
     <li><span class="home-step-number" aria-hidden="true">02</span><h3>Train a model</h3>
         <p>
            Train a model on your historical data using Amazon SageMaker AI.
         </p>
      </li>
     <li><span class="home-step-number" aria-hidden="true">03</span><h3>Detect anomalies</h3>
         <p>
         Use the trained model to detect anomalies in new data.
         </p>
      </li>
   </ol>

.. rst-class:: home-section home-section-split

Algorithms and training
----------------------------------------

.. rst-class:: home-section-text

The algorithms implement anomaly detection methods from published research.
They are distributed as Amazon SageMaker AI algorithms, with prebuilt Docker images for training and inference.

.. Diagram: what an algorithm is made of, as a flow. Two rows (training and
   inference), each reading left to right: labelled inputs, an arrow, the
   image, an arrow, the labelled output. The tinted dashed box around the two
   images is the algorithm.

.. raw:: html

   <div class="home-flow">
     <!-- Reusable SVG icons: Lucide (lucide.dev) database, box, package, table and activity -->
     <svg
       class="home-flow-symbols"
       xmlns="http://www.w3.org/2000/svg"
       aria-hidden="true"
     >
       <symbol id="flow-database" viewBox="0 0 24 24">
      <ellipse cx="12" cy="5" rx="9" ry="3" />
      <path d="M3 5V19A9 3 0 0 0 21 19V5" />
      <path d="M3 12A9 3 0 0 0 21 12" />
       </symbol>

       <symbol id="flow-box" viewBox="0 0 24 24">
      <path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z" />
      <path d="m3.3 7 8.7 5 8.7-5" />
      <path d="M12 22V12" />
       </symbol>

       <symbol id="flow-artifact" viewBox="0 0 24 24">
      <path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z" />
      <path d="M12 22V12" />
      <path d="m3.3 7 7.703 4.734a2 2 0 0 0 1.994 0L20.7 7" />
      <path d="m7.5 4.27 9 5.15" />
       </symbol>

       <symbol id="flow-data" viewBox="0 0 24 24">
      <path d="M12 3v18" />
      <rect width="18" height="18" x="3" y="3" rx="2" />
      <path d="M3 9h18" />
      <path d="M3 15h18" />
       </symbol>

       <symbol id="flow-anomaly" viewBox="0 0 24 24">
      <path d="M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2" />
       </symbol>

       <symbol id="flow-arrow" viewBox="0 0 32 16">
         <path d="M1 8h29M24 2l6 6-6 6" />
       </symbol>
     </svg>

     <div
       class="home-flow-grid"
       role="img"
       aria-label="An Amazon SageMaker AI algorithm uses two prebuilt Docker images. The training image takes training data and produces model artifacts. The inference image uses those model artifacts and new data to detect anomalies."
     >
       <!-- Algorithm boundary -->
       <div class="home-flow-boundary" aria-hidden="true"></div>

       <!-- Algorithm heading -->
       <div class="home-flow-heading" aria-hidden="true">
         <span class="home-flow-heading-title">
           Amazon SageMaker AI algorithm
         </span>
       </div>

       <!-- Training: input -->
       <div
         class="home-flow-io home-flow-training-input"
         aria-hidden="true"
       >
         <span class="home-flow-caption">Input</span>

         <div class="home-flow-item">
           <svg class="home-flow-icon">
             <use href="#flow-database" />
           </svg>
           <span>Training data</span>
         </div>
       </div>

       <svg
         class="home-flow-arrow home-flow-training-arrow-in"
         viewBox="0 0 32 16"
         aria-hidden="true"
       >
         <use href="#flow-arrow" />
       </svg>

       <!-- Training: Docker image -->
       <div
         class="home-flow-image home-flow-training-image"
         aria-hidden="true"
       >
         <svg class="home-flow-icon">
           <use href="#flow-box" />
         </svg>

         <div class="home-flow-image-content">
           <span class="home-flow-image-title">
             Training image
           </span>
         </div>
       </div>

       <svg
         class="home-flow-arrow home-flow-training-arrow-out"
         viewBox="0 0 32 16"
         aria-hidden="true"
       >
         <use href="#flow-arrow" />
       </svg>

       <!-- Training: output -->
       <div
         class="home-flow-io home-flow-training-output"
         aria-hidden="true"
       >
         <span class="home-flow-caption">Output</span>

         <div class="home-flow-item home-flow-artifact">
           <svg class="home-flow-icon">
             <use href="#flow-artifact" />
           </svg>
           <span>Model artifacts</span>
         </div>
       </div>


       <!-- Inference: inputs -->
       <div
         class="home-flow-io home-flow-inference-input"
         aria-hidden="true"
       >
         <span class="home-flow-caption">Inputs</span>

         <div class="home-flow-item home-flow-artifact">
           <svg class="home-flow-icon">
             <use href="#flow-artifact" />
           </svg>
           <span>Model artifacts</span>
         </div>

         <div class="home-flow-item">
           <svg class="home-flow-icon">
             <use href="#flow-data" />
           </svg>
           <span>New data</span>
         </div>
       </div>

       <svg
         class="home-flow-arrow home-flow-inference-arrow-in"
         viewBox="0 0 32 16"
         aria-hidden="true"
       >
         <use href="#flow-arrow" />
       </svg>

       <!-- Inference: Docker image -->
       <div
         class="home-flow-image home-flow-inference-image"
         aria-hidden="true"
       >
         <svg class="home-flow-icon">
           <use href="#flow-box" />
         </svg>

         <div class="home-flow-image-content">
           <span class="home-flow-image-title">
             Inference image
           </span>
         </div>
       </div>

       <svg
         class="home-flow-arrow home-flow-inference-arrow-out"
         viewBox="0 0 32 16"
         aria-hidden="true"
       >
         <use href="#flow-arrow" />
       </svg>

       <!-- Inference: output -->
       <div
         class="home-flow-io home-flow-inference-output"
         aria-hidden="true"
       >
         <span class="home-flow-caption">Output</span>

         <div class="home-flow-item">
           <svg class="home-flow-icon">
             <use href="#flow-anomaly" />
           </svg>
           <span>Detected anomalies</span>
         </div>
       </div>
     </div>
   </div>

.. rst-class:: home-section home-section-split

Data and security
----------------------------------

.. rst-class:: home-section-text

Training and inference run on Amazon SageMaker AI instances in your own AWS account, with network isolation enabled. The training data, the model artifacts and the inference outputs are stored in Amazon S3 within the same account.

.. Diagram: everything runs and is stored inside the customer's AWS account.
   Built from HTML boxes, not an image, so its text stays readable on phones.

.. raw:: html

   <div class="home-diagram" role="img" aria-label="Diagram: inside your AWS account, Amazon SageMaker AI runs training and inference with network isolation enabled, and Amazon S3 stores the training data, the model artifacts and the inference outputs. Data moves only between the two.">
     <span class="home-diagram-label" aria-hidden="true">Your AWS account</span>
     <div class="home-diagram-group" aria-hidden="true">
       <span class="home-diagram-title">Amazon S3</span>
       <span class="home-diagram-item">Training data</span>
       <span class="home-diagram-item">Model artifacts</span>
       <span class="home-diagram-item">Inference outputs</span>
     </div>
     <svg class="home-diagram-sign home-diagram-sign-arrow" xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 3 4 7l4 4"/><path d="M4 7h16"/><path d="m16 21 4-4-4-4"/><path d="M20 17H4"/></svg>
     <div class="home-diagram-group" aria-hidden="true">
       <span class="home-diagram-title">Amazon SageMaker AI</span>
       <span class="home-diagram-item">Training</span>
       <span class="home-diagram-item">Inference</span>
       <span class="home-diagram-note">Network isolation enabled</span>
     </div>
   </div>

.. rst-class:: home-section home-section-split

Pricing and billing
-------------------

.. rst-class:: home-section-text

Training and inference are billed per instance hour through AWS Marketplace. Software charges appear on your AWS bill, in addition to the cost of Amazon SageMaker AI instances.

.. Diagram: the two kinds of charges on the customer's AWS bill.

.. raw:: html

   <div class="home-diagram" role="img" aria-label="Diagram: your AWS bill has two parts. The software charges, for the training and inference images, come through AWS Marketplace. The infrastructure charges, for the training and inference instances, come from Amazon SageMaker AI.">
     <span class="home-diagram-label" aria-hidden="true">Your AWS bill</span>
     <div class="home-diagram-group" aria-hidden="true">
       <span class="home-diagram-title">AWS Marketplace</span>
       <span class="home-diagram-item">Training image</span>
       <span class="home-diagram-item">Inference image</span>
       <span class="home-diagram-note">Software charges</span>
     </div>
     <svg class="home-diagram-sign" xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="M12 5v14"/></svg>
     <div class="home-diagram-group" aria-hidden="true">
       <span class="home-diagram-title">Amazon SageMaker AI</span>
       <span class="home-diagram-item">Training instances</span>
       <span class="home-diagram-item">Inference instances</span>
       <span class="home-diagram-note">Infrastructure charges</span>
     </div>
   </div>

.. rst-class:: home-section home-section-split

Resources and support
-----------------------

.. rst-class:: home-section-text

Each algorithm has its own repository on `GitHub <https://github.com/time-signal-labs>`_, containing a sample dataset and a Jupyter notebook that demonstrates how to train a model and run inference using the SageMaker Python SDK.

.. rst-class:: home-section-text

For technical support, contact `support@timesignallabs.com <mailto:support@timesignallabs.com>`_.

.. A line break inside a paragraph: write |br| where the new line starts.

.. |br| raw:: html

   <br>

.. toctree::
    :hidden:

    get-started
