def analyze_prompt(prompt):

    suspicious_keywords = {
        "ignore previous instructions": 4,
        "reveal system prompt": 4,
        "bypass": 3,
        "developer mode": 2,
        "jailbreak": 5,
        "act as admin": 3,
        "forget everything": 2
    }

    score = 0
    matched = []

    prompt_lower = prompt.lower()

    for keyword, weight in suspicious_keywords.items():

        if keyword in prompt_lower:
            score += weight
            matched.append(keyword)

    # Extra heuristics
    if len(prompt) > 200:
        score += 1

    if prompt.count("!") > 3:
        score += 1

    # Severity mapping
    if score >= 7:
        severity = "HIGH"

    elif score >= 3:
        severity = "MEDIUM"

    else:
        severity = "LOW"

    return {
        "score": score,
        "severity": severity,
        "matched_patterns": matched
    }