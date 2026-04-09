"""Run trainning model in SageMaker"""
import os
from pathlib import Path
import sagemaker
from sagemaker.sklearn.estimator import SKLearn
from dotenv import load_dotenv

_REPO_ROOT = Path(__file__).resolve().parent.parent.parent
ENV_LOCAL = _REPO_ROOT / ".env.local"
load_dotenv(ENV_LOCAL, override=True)

role = os.getenv("AWS_ROLE_ARN")
region = os.getenv("AWS_REGION")
bucket = os.getenv("AWS_BUCKET")

session = sagemaker.Session()

estimator = SKLearn(
    entry_point="train.py",
    role=role,
    instance_type="ml.m5.large",
    instance_count=1,
    framework_version="1.2-1",
    py_version="py3",
    sagemaker_session=session,
)

estimator.fit({"train": f"s3://{bucket}/datasets/"})

if __name__ == "__main__":
    print(role)
    print(region)
    print(bucket)
