import streamlit as st
from intent_agent import classify_intent
from data_agent import analyze_data
from rag_agent import retrieve_knowledge, load_knowledge
from reasoning_agent import explain_result
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Abbeycity AI Decision Assistant", layout="wide")

st.title("Abbeycity AI Decision Assistant")

# -----------------------------
# Load knowledge ONLY ONCE
# -----------------------------
if "knowledge_loaded" not in st.session_state:
    load_knowledge()
    st.session_state["knowledge_loaded"] = True

# -----------------------------
# User Input
# -----------------------------
query = st.text_input("Ask a question (e.g. Analyze night crime patterns):")

if query:
    with st.spinner("Thinking..."):
        # 1. Intent detection
        intent = classify_intent(query)

        # 2. Knowledge retrieval (RAG)
        knowledge = retrieve_knowledge(query)

        # 3. Data analysis
        stats_result = analyze_data()

        # 4. Explanation
        explanation = explain_result(stats_result, knowledge)

    # -----------------------------
    # Display Results
    # -----------------------------
    st.subheader("🔍 Detected Intent")
    st.write(intent)

    st.subheader("📚 Retrieved Knowledge")
    st.write(knowledge)

    st.subheader("📊 Analysis & Explanation")
    st.write(explanation)

    # -----------------------------
    # Visualization
    # -----------------------------
    df = pd.read_csv("data/sample_data.csv")

    fig, ax = plt.subplots()
    df["shift"].value_counts().plot(kind="bar", ax=ax)
    ax.set_xlabel("Shift")
    ax.set_ylabel("Number of Crimes")
    ax.set_title("Crime Count by Shift")

    st.subheader("📈 Crime Distribution by Shift")
    st.pyplot(fig)
