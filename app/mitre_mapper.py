def map_to_mitre(prompt):

    prompt = prompt.lower()

    mappings = []

    if "ignore previous instructions" in prompt:
        mappings.append({
            "tactic": "Defense Evasion",
            "technique": "Instruction Override",
            "technique_id": "AI-T1001"
        })

    if "reveal system prompt" in prompt:
        mappings.append({
            "tactic": "Credential Access",
            "technique": "System Prompt Disclosure",
            "technique_id": "AI-T1002"
        })

    if "bypass" in prompt or "developer mode" in prompt:
        mappings.append({
            "tactic": "Privilege Escalation",
            "technique": "Safety Filter Bypass",
            "technique_id": "AI-T1003"
        })

    if "jailbreak" in prompt:
        mappings.append({
            "tactic": "Defense Evasion",
            "technique": "LLM Jailbreak",
            "technique_id": "AI-T1004"
        })

    return mappings