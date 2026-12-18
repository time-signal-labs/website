:layout: page

Get started
===========

When you subscribe to an algorithm on AWS Marketplace, you get its Amazon Resource Name (ARN). With this ARN, you create an estimator using the SageMaker Python SDK. The code below uses version 2 of the SDK.

.. code-block:: python

   from sagemaker.algorithm import AlgorithmEstimator

   # Estimator
   estimator = AlgorithmEstimator(
       algorithm_arn="<algorithm-arn>", # ARN from AWS Marketplace
       role="<sagemaker-execution-role>",
       instance_count=1,
       instance_type="<instance-type>",
   )

You then train it on your data in Amazon S3. The trained model is saved to your S3 bucket.

.. code-block:: python

   # Training
   estimator.fit({"training": "s3://<bucket>/train/"})

After training has completed, there are two inference options.

Batch inference makes predictions for a dataset stored in S3 and writes the results back to S3.

.. code-block:: python

   # Batch inference
   transformer = estimator.transformer(
       instance_count=1,
       instance_type="<instance-type>",
   )
   transformer.transform(
       "s3://<bucket>/test/",
       content_type="<content-type>",
   )

Real-time inference deploys the model to an endpoint, an API that you can invoke with the data.

.. code-block:: python

   # Real-time inference
   predictor = estimator.deploy(
       initial_instance_count=1,
       instance_type="<instance-type>",
   )

