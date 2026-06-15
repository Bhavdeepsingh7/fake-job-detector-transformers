def extract_risk_signals(job_text):

    text = job_text.lower()

    signals = []

    keywords = {
        "registration fee":
            "Requests a registration fee",

        "verification fee":
            "Requests a verification fee",

        "deposit":
            "Mentions a deposit payment",

        "processing charge":
            "Requests a processing charge",

        "pay before":
            "Requires payment before onboarding",

        "earn":
            "Contains earnings-related language",

        "immediate hiring":
            "Uses urgency-based hiring language",

        "limited seats":
            "Uses scarcity tactics",

        "no experience":
            "Requires little or no experience"
    }

    for keyword, explanation in keywords.items():

        if keyword in text:
            signals.append(explanation)

    return signals