:layout: landing

.. rst-class:: hero

Anomaly detection software for time series data
================================================

.. rst-class:: hero-cta

`Available on AWS Marketplace <https://aws.amazon.com/marketplace/seller-profile?id=seller-nkd47o2qbdvb2>`__

.. What the product is, in one sentence without a title, then how using and
   buying the algorithms works: a title and a short paragraph each.

.. raw:: html

   <div class="features" id="more">
     <div class="feature">
       <p class="feature-text">Trainable machine learning algorithms for anomaly detection on time series data, packaged as Amazon SageMaker containers and available on AWS Marketplace.</p>
     </div>
     <div class="feature">
       <p class="feature-title">Usage</p>
       <p class="feature-text">When you subscribe to an algorithm on AWS Marketplace, you get its Amazon Resource Name (ARN), the identifier that refers to it in code. With the ARN you create an estimator using the SageMaker Python SDK, and train it on your data in Amazon S3, the AWS storage service. The trained model is saved to your S3 bucket.</p>
       <p class="feature-text">After training has completed, there are two inference options. Batch inference makes predictions for a whole dataset stored in S3 and writes the results back to S3. Real-time inference deploys the model to an endpoint, an API that your applications can call to get predictions on new data.</p>

.. rst-class:: hero-code

.. code-block:: python

   from sagemaker.algorithm import AlgorithmEstimator

   # Estimator
   estimator = AlgorithmEstimator(
       algorithm_arn="<algorithm-arn>", # Algorithm ARN from AWS Marketplace
       role="<sagemaker-execution-role>",
       instance_count=1,
       instance_type="<instance-type>",
   )

   # Training
   estimator.fit({"training": "s3://<bucket>/train/"})

   # Batch inference
   transformer = estimator.transformer(
       instance_count=1,
       instance_type="<instance-type>",
   )
   transformer.transform("s3://<bucket>/test/", content_type="<content-type>")

   # Real-time inference
   predictor = estimator.deploy(
       initial_instance_count=1,
       instance_type="<instance-type>",
   )

.. raw:: html

     </div>
     <div class="feature">
       <p class="feature-title">Data and security</p>
       <p class="feature-text">Training and inference run on SageMaker instances in your own AWS account. Algorithms from AWS Marketplace run with network isolation, so the container has no internet access: it reads the data from S3, and writes the trained model and the predictions back to S3. </p>
     </div>
     <div class="feature">
       <p class="feature-title">Pricing and billing</p>
       <p class="feature-text">You subscribe to an algorithm on AWS Marketplace, and the charges appear on your usual AWS bill. You pay for the time your training jobs, batch transform jobs and endpoints are running.</p>
     </div>
   </div>
