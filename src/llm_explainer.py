import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


def explain_prediction(
    job_text,
    fraud_probability,
    prediction,
    signals
):

    prompt = f"""
You are an expert job fraud analyst.

Job Classification:
{prediction}

Fraud Probability:
{fraud_probability:.2f}%

Detected Risk Signals:
{signals}

Job Posting:
{job_text[:3000]}

Your task:
- Explain why the posting appears legitimate or suspicious.
- Reference the detected risk signals.
- Highlight any warning signs found in the text.
- Provide concise bullet points.
- Give practical advice for the applicant.
- Do not invent information that is not present.
"""

    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional fraud detection analyst. "
                    "Your explanations should be factual, concise, and based only on the provided job posting."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=1500
    )

    return response.choices[0].message.content