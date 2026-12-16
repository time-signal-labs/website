:layout: landing

.. rst-class:: hero

Machine learning algorithms for time series data
================================================

.. rst-class:: hero-sub

Built for Amazon SageMaker

.. rst-class:: hero-cta

`Available on AWS Marketplace <https://aws.amazon.com/marketplace/seller-profile?id=seller-nkd47o2qbdvb2>`__

.. What the algorithms are and how buying them works: a title and a short
   paragraph each.

.. raw:: html

   <div class="features" id="more">
     <div class="feature">
       <p class="feature-title">Training and inference</p>
       <p class="feature-text">Each algorithm has two parts: training and inference. Training fits a model to your own time series. You start a training job in Amazon SageMaker and point it at your data in Amazon S3, the AWS storage service. When the job finishes, the trained model is saved to your S3 bucket.</p>
       <p class="feature-text">Inference uses the trained model to make predictions, in one of two ways. A real-time endpoint is an API that your applications can call: you send it new data and it returns predictions, and it keeps running until you stop it. A batch transform job makes predictions for a whole dataset stored in S3, writes the results back to S3, and stops when it's done.</p>
       <p class="feature-text">Both take a few lines of code with the SageMaker Python SDK. When you subscribe to an algorithm on AWS Marketplace, you get its ARN, the identifier you use to refer to it in the code:</p>

.. SageMaker Python SDK v2. In v3, AlgorithmEstimator is replaced by
   sagemaker.train.ModelTrainer(algorithm_name=...).

.. rst-class:: hero-code

.. code-block:: python

   from sagemaker.algorithm import AlgorithmEstimator

   estimator = AlgorithmEstimator(
       algorithm_arn="<algorithm-arn>",
       role="<sagemaker-execution-role>",
       instance_count=1,
       instance_type="<instance-type>",
   )

   # Training
   estimator.fit({"training": "s3://<bucket>/train/"})

   # Inference: real-time endpoint
   predictor = estimator.deploy(
       initial_instance_count=1,
       instance_type="<instance-type>",
   )

   # Inference: batch transform job
   transformer = estimator.transformer(
       instance_count=1,
       instance_type="<instance-type>",
   )
   transformer.transform("s3://<bucket>/test/", content_type="<content-type>")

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

.. toctree::
    :hidden:

    algorithms
    blog
