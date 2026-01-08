# Abbeycity AI Decision Assistant

## 🚀 Project Overview

Abbeycity AI Decision Assistant is a **job-ready AI engineering portfolio project** that demonstrates how to design and build a **multi-agent AI system** for data-driven decision making.

The system combines:

* **Intent classification**
* **Retrieval-Augmented Generation (RAG)**
* **Statistical data analysis**
* **Explainable reasoning**
* **Interactive visualization**

All core components run **locally**, making the system reliable, cost-free, and suitable for real-world deployment.

---

## 🎯 Problem Statement

Decision-makers often struggle to extract actionable insights from raw data. This project shows how AI agents can:

* Understand user questions
* Retrieve relevant domain knowledge
* Analyze datasets
* Explain results clearly

The demo use case focuses on **crime analysis**, but the architecture is domain-agnostic.

---

## 🧠 System Architecture

```
User Query
   ↓
Intent Agent (local rule-based NLP)
   ↓
RAG Agent (ChromaDB + local embeddings)
   ↓
Data Agent (Pandas statistical analysis)
   ↓
Reasoning Agent (explainable logic)
   ↓
Streamlit UI + Visualization
```

---

## 🤖 AI Agents Explained

### 1️⃣ Intent Agent

* Classifies user intent using keyword-based logic
* Runs fully locally (no API calls)
* Example intents:

  * Crime Analysis
  * Statistical Analysis
  * Spatial / GIS Analysis

**Why this matters:**
Fast, deterministic, and cost-efficient intent detection.

---

### 2️⃣ RAG Agent (Retrieval-Augmented Generation)

* Uses **ChromaDB** as a vector database
* Uses **SentenceTransformers (MiniLM)** for local embeddings
* Retrieves the most relevant knowledge snippets for a query

**Why this matters:**
Avoids hallucination and grounds responses in domain knowledge.

---

### 3️⃣ Data Agent

* Uses **Pandas** to analyze structured data
* Computes statistics such as crime frequency by shift

**Why this matters:**
Bridges AI reasoning with real numerical evidence.

---

### 4️⃣ Reasoning Agent

* Combines:

  * Statistical results
  * Retrieved knowledge
* Produces human-readable explanations

**Why this matters:**
Explainability is critical for trust and decision support systems.

---

## 📊 Visualization

* Built with **Matplotlib** and **Streamlit**
* Displays crime distribution by shift
* Enables intuitive understanding of trends

---

## 🛠️ Tech Stack

| Component     | Technology                    |
| ------------- | ----------------------------- |
| Frontend      | Streamlit                     |
| Vector DB     | ChromaDB                      |
| Embeddings    | SentenceTransformers (MiniLM) |
| Data Analysis | Pandas                        |
| Visualization | Matplotlib                    |
| Language      | Python                        |

---

## ▶️ How to Run the Project

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install streamlit pandas matplotlib chromadb sentence-transformers

# Run app
streamlit run app.py
```

---

## 💡 Example Questions to Try

* "How does GIS help crime analysis?"
* "Why are night crimes higher?"
* "What role does AI play in decision making?"

---

## 🏆 Why This Project Stands Out

✔ Multi-agent AI design
✔ Retrieval-Augmented Generation (RAG)
✔ Local embeddings (no API dependency)
✔ Explainable AI reasoning
✔ Clean architecture
✔ Interview-ready

This project demonstrates **AI engineering thinking**, not just model usage.

---

## 🔮 Future Improvements

* Optional LLM-based reasoning toggle
* PDF / CSV document ingestion
* Model-based intent classification
* Deployment with Docker

---

## 👤 Author

**Ofobutu Abiodun Emmanuel**
AI Engineer | Data Analyst | GIS Specialist

---

> This project was built to demonstrate practical AI system design suitable for real-world applications and AI engineering roles.
