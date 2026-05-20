import json
import streamlit as st
import matplotlib.pyplot as plt

from detector import analyze_prompt
from logger import save_log
from alerts import generate_alert
from mitre_mapper import map_to_mitre
from correlation import detect_attack_campaign
from llm import ask_llm
# Page Config
st.set_page_config(
    page_title="PromptShield",
    layout="wide"
)

# Title
st.title("PromptShield 🔐")
st.subheader("Prompt Injection Detection System")

# User Input
prompt = st.text_area("Enter Prompt")

# Analyze Button
if st.button("Analyze"):

    # Detection
    
    result = analyze_prompt(prompt)

 # Block dangerous prompts

    if result["severity"] == "HIGH":

        st.error("⚠️ Prompt Blocked")

    else:

        llm_response = ask_llm(prompt)

        st.write("### 🤖 AI Response")

        st.success(llm_response)
    # Save Log
    save_log(prompt, result)

    # Alerts
    alerts = generate_alert(result, prompt)

    # MITRE-style Mapping
    mitre_data = map_to_mitre(prompt)

    # Result Section
    st.write("### 📌 Detection Result")
    st.json(result)

    # Severity Status
    if result["severity"] == "HIGH":
        st.error("⚠️ High Risk Prompt Detected")

    elif result["severity"] == "MEDIUM":
        st.warning("⚠️ Medium Risk Prompt")

    else:
        st.success("✅ Low Risk Prompt")

    # Alerts Section
    if alerts:
        st.write("### 🚨 Alerts")
        st.json(alerts)

    # MITRE Mapping Section
    if mitre_data:
        st.write("### 🎯 MITRE-style Mapping")
        st.json(mitre_data)

# Attack History + Metrics
st.write("## 📊 Security Dashboard")
try:

    # Read Logs
    with open(r"C:\Users\Admin\PromptShield\app\logs.json", "r") as f:

        logs = [json.loads(line) for line in f.readlines()]

    # Correlation Logic
    campaign = detect_attack_campaign(logs)

    # Metrics
    total_logs = len(logs)

    high_count = sum(
        1 for log in logs
        if log["severity"] == "HIGH"
    )

    medium_count = sum(
        1 for log in logs
        if log["severity"] == "MEDIUM"
    )

    low_count = sum(
        1 for log in logs
        if log["severity"] == "LOW"
    )

    # Metrics UI
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Events",
        total_logs
    )

    col2.metric(
        "High Alerts",
        high_count
    )

    col3.metric(
        "Medium Alerts",
        medium_count
    )

    col4.metric(
        "Low Alerts",
        low_count
    )
    # Severity Distribution Chart

    st.write("### 📈 Severity Distribution")

    labels = ["HIGH", "MEDIUM", "LOW"]

    sizes = [
    high_count,
    medium_count,
    low_count
    ]

    fig, ax = plt.subplots(figsize=(3,3))

    ax.pie(
    sizes,
    labels=labels,
    autopct="%1.1f%%"
    )
    ax.axis("equal")

    st.pyplot(fig, use_container_width=False)
    # Attack History Table
    st.write("### 📜 Attack History")

    st.dataframe(
        logs[::-1],
        use_container_width=True
    )

    # Correlation Alert
    if campaign["campaign_detected"]:

        st.error(
            "🚨 Potential Prompt Injection Campaign Detected"
        )

        st.json(campaign)

except Exception as e:

    st.info("No logs yet")

    st.error(e)