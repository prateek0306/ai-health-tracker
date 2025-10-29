import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------
# App Title & Description
# ---------------------------
st.set_page_config(page_title="AI Health Tracker", layout="centered")
st.title("🏥 AI-Based Health Tracker")
st.write("Track your daily health metrics and get AI-powered insights instantly.")

# ---------------------------
# Session State Initialization
# ---------------------------
if "data" not in st.session_state:
    st.session_state["data"] = pd.DataFrame(columns=["Heart Rate", "Sleep Hours", "Calories", "Steps", "Health Score"])

# ---------------------------
# User Input Section
# ---------------------------
st.subheader("Enter Your Daily Health Metrics")

col1, col2 = st.columns(2)
heart_rate = col1.number_input("❤️ Average Heart Rate (bpm)", 50, 200, 80)
sleep_hours = col2.number_input("😴 Sleep Duration (hours)", 0.0, 24.0, 7.0)

col3, col4 = st.columns(2)
calories = col3.number_input("🔥 Calories Consumed", 100, 6000, 2200)
steps = col4.number_input("🚶 Steps Walked", 0, 30000, 8000)

# ---------------------------
# Simple AI Health Analysis Function
# ---------------------------
def calculate_health_score(hr, sleep, cal, steps):
    score = 100
    # Penalize based on HR, Sleep, and Calories
    if hr > 100: score -= 10
    if sleep < 6: score -= 15
    if cal > 3000: score -= 10
    if steps < 5000: score -= 10
    score = max(0, min(100, score))
    return score

health_score = calculate_health_score(heart_rate, sleep_hours, calories, steps)

# ---------------------------
# Submit Button
# ---------------------------
if st.button("📊 Analyze & Save"):
    new_entry = pd.DataFrame({
        "Heart Rate": [heart_rate],
        "Sleep Hours": [sleep_hours],
        "Calories": [calories],
        "Steps": [steps],
        "Health Score": [health_score]
    })
    st.session_state["data"] = pd.concat([st.session_state["data"], new_entry], ignore_index=True)
    st.success("Data added successfully!")

# ---------------------------
# Display Data and Insights
# ---------------------------
if not st.session_state["data"].empty:
    st.subheader("📈 Your Health Trends")

    df = st.session_state["data"]

    # Plot trends
    fig, ax = plt.subplots()
    ax.plot(df.index + 1, df["Health Score"], marker="o", label="Health Score")
    ax.set_xlabel("Days")
    ax.set_ylabel("Health Score")
    ax.set_ylim(0, 100)
    ax.legend()
    st.pyplot(fig)

    # Display insights
    st.subheader("🤖 AI Insights")
    if health_score > 80:
        st.success("✅ Great job! You're maintaining a healthy lifestyle.")
    elif health_score > 60:
        st.info("⚠️ Good progress, but focus on improving sleep or activity levels.")
    else:
        st.warning("❗Your health metrics indicate room for improvement. Try adjusting your diet or exercise.")

    # Display table
    st.dataframe(df)

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.caption("Personal Health Tracker PWA Prototype")
