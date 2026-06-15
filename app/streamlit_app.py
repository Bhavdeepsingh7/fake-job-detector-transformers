import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import streamlit as st
from src.predictor import predict_job
from src.llm_explainer import explain_prediction

st.title("🚨 AI Fake Job Detector")

job_text = st.text_area(
    "Paste Job Description",
    height=300
)

if st.button("Analyze"):

    result = predict_job(job_text)
    st.session_state["result"] = result
    st.session_state["job_text"] = job_text


if "result" in st.session_state:

    result = st.session_state["result"]


    st.subheader("Analysis Result")

    fraud_score = result["fraud_probability"]

    st.progress(fraud_score / 100)

    st.metric(
        "Fraud Probability",
        f"{fraud_score}%"
        )

    if result["prediction"] == "Legitimate":
        st.success("✅ Legitimate Job Posting")
    else:
        st.error("🚨 Potentially Fraudulent Job Posting")

    if result["risk"] == "Low":
        st.success("Low Risk")
    elif result["risk"] == "Medium":
        st.warning("Medium Risk")
    else:
        st.error("High Risk")


    if st.button("Generate AI Explanation"):

        explanation = explain_prediction(
            st.session_state["job_text"],
            st.session_state["result"]["fraud_probability"],
            st.session_state["result"]["prediction"],
            st.session_state["result"]["signals"]
        )

        st.session_state["explanation"] = explanation

if "explanation" in st.session_state:

    st.subheader("AI Explanation")

    st.markdown(
        st.session_state["explanation"]
    )