def detect_attack_campaign(logs):

    high_count = 0

    for log in logs:

        if log["severity"] == "HIGH":
            high_count += 1

    if high_count >= 3:

        return {
            "campaign_detected": True,
            "message": "Potential Prompt Injection Campaign Detected",
            "high_severity_events": high_count
        }

    return {
        "campaign_detected": False
    }