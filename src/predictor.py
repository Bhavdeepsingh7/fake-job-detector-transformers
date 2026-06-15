import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)
from src.risk_analyzer import (
    extract_risk_signals
)

MODEL_PATH = "bhavdeepsingh/fake_job_detector_model"

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH
)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_PATH
)

model.eval()

def predict_job(job_text):

    inputs = tokenizer(
        job_text,
        return_tensors="pt",
        truncation=True,
        max_length=512,
        padding=True
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probs = torch.softmax(
        outputs.logits,
        dim=1
    )

    legit_prob = probs[0][0].item()
    fraud_prob = probs[0][1].item()

    prediction = "Legitimate" if legit_prob > fraud_prob else "Fraudulent"

    if fraud_prob < 0.3:
        risk = "Low"

    elif fraud_prob < 0.7:
        risk = "Medium"

    else:
        risk = "High"

    if fraud_prob > 0.7:
        explanation = [
        "High fraud risk detected",
        "Review company information carefully"
        ]
    else:
        explanation = [
        "No major fraud indicators detected"
        ]


    signals = extract_risk_signals(
    job_text
)
    
    return {
    "prediction": prediction,
    "fraud_probability": round(fraud_prob * 100, 2),
    "legitimate_probability": round(legit_prob * 100, 2),
    "risk": risk,
    "signals": signals,
    "explanation": explanation
    }

