from datetime import datetime

def generate_alert(result, prompt):

    alerts = []

    if result["severity"] == "HIGH":
        alerts.append({
            "timestamp": str(datetime.now()),
            "alert_type": "PROMPT_INJECTION",
            "severity": "HIGH",
            "message": "High risk prompt injection attempt detected",
            "prompt": prompt
        })

    return alerts