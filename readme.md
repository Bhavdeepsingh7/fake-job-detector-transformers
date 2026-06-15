# 🚨 AI-Powered Fake Job Posting Detector

An end-to-end NLP system that detects fraudulent job postings using a fine-tuned DistilBERT model and provides explainable AI-powered risk analysis.

## Overview

Online job fraud has become increasingly common, causing applicants to lose money, personal information, and valuable time. This project uses transformer-based NLP techniques to automatically classify job postings as legitimate or fraudulent and generates human-readable explanations for the prediction.

## Features

* Fine-tuned DistilBERT for fraud detection
* Fraud probability scoring
* Risk level classification (Low / Medium / High)
* Rule-based risk signal extraction
* Gemini-powered AI explanations
* Interactive Streamlit web application
* Explainable AI workflow

## Dataset

Dataset: Fake Job Postings Dataset

* Total samples: 17,880
* Legitimate jobs: 17,014
* Fraudulent jobs: 866

Class distribution:

* Legitimate: 95.16%
* Fraudulent: 4.84%

This severe class imbalance required careful evaluation using Precision, Recall, and F1-score rather than accuracy alone.

---

## Project Pipeline

Job Posting
→ Text Preprocessing
→ DistilBERT Classifier
→ Fraud Probability
→ Risk Signal Detection
→ Gemini AI Explanation
→ Final Risk Assessment

---

## Model Development

### Baseline 1: TF-IDF + Logistic Regression

* Precision: 0.621
* Recall: 0.825
* F1 Score: 0.709

### Baseline 2: TF-IDF + Engineered Features

Features:

* text_length
* has_company_logo
* has_questions
* telecommuting

Results:

* Precision: 0.748
* Recall: 0.769
* F1 Score: 0.759

### Final Model: Fine-Tuned DistilBERT

Results:

* Accuracy: 0.9855
* Precision: 0.9145
* Recall: 0.7483
* F1 Score: 0.8231

---

## Performance Comparison

| Model             | Precision | Recall |    F1 |
| ----------------- | --------: | -----: | ----: |
| TF-IDF            |     0.621 |  0.825 | 0.709 |
| TF-IDF + Features |     0.748 |  0.769 | 0.759 |
| DistilBERT        |     0.915 |  0.748 | 0.823 |

---

## Explainable AI Layer

The project combines:

1. Transformer-based fraud detection
2. Rule-based risk signal extraction
3. Gemini-powered explanation generation

Example detected signals:

* Registration fee request
* Verification deposit
* Processing charge
* Urgency tactics
* Unrealistic earnings claims

---

## Streamlit Application

Users can:

* Paste job descriptions
* Analyze fraud probability
* View risk level
* See detected risk signals
* Generate AI explanations

---

## Tech Stack

* Python
* PyTorch
* Hugging Face Transformers
* DistilBERT
* Scikit-learn
* Streamlit
* Gemini 2.5 Flash
* Pandas
* NumPy

---

## Installation

```bash
git clone https://github.com/Bhavdeepsingh7/fake-job-detector-transformers.git

cd fake-job-detector-transformers

pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Run:

```bash
streamlit run app/streamlit_app.py
```

---

## Future Improvements

* OCR support for job screenshots
* LinkedIn URL analysis
* PDF job description analysis
* Batch job screening
* Advanced calibration for fraud probabilities

---

## Author

Bhavdeep Singh

Built as an end-to-end NLP and transformer-based machine learning project focused on real-world fraud detection and explainable AI.
