import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"


from src.predictor import predict_job

job = """
Software Engineer

Requirements:
- Python
- DSA
- System Design

Benefits:
- Health Insurance
"""

print(
    predict_job(job)
)

