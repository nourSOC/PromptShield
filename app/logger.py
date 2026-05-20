import json
from datetime import datetime
import uuid

LOG_FILE = r"C:\Users\Admin\PromptShield\app\logs.json"

def save_log(prompt, result):

    log_entry = {
        "event_id": str(uuid.uuid4()),

        "timestamp": datetime.utcnow().isoformat(),

        "prompt": prompt,

        "risk_score": result["score"],

        "severity": result["severity"],

        "matched_patterns": result["matched_patterns"],

        "event_type": "prompt_injection_detection"
    }

    with open(LOG_FILE, "a") as f:

        f.write(json.dumps(log_entry) + "\n")