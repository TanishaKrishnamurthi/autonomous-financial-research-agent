# 🤖 Autonomous Financial Research Agent

<p align="center">

**ZeTheta Project 1A – Autonomous Financial Research Agent**

An AI-powered financial research assistant that autonomously collects, evaluates, synthesizes, and generates professional equity research reports using multiple financial data sources and a LangGraph-based multi-agent workflow.

</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red?logo=streamlit)
![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-green)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange?logo=google)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

</p>

---

# 📖 Project Overview

The **Autonomous Financial Research Agent** is an AI-powered multi-agent system that automates the workflow of a junior financial analyst.

Instead of manually gathering company information from multiple financial platforms, the agent independently researches a company, evaluates the collected information, synthesizes insights from multiple sources, and generates a structured investment research report.

The project is built using **LangGraph**, where multiple specialized AI agents collaborate to perform different tasks such as planning, company symbol extraction, financial data collection, evaluation, report generation, memory retrieval, and report storage.

This project was developed as part of **ZeTheta Project 1A**.

---

# ✨ Features

- 🔍 Automatic company symbol extraction from natural language queries
- 📊 Financial data collection from multiple trusted sources
- 📰 Latest financial news aggregation
- 📄 SEC EDGAR filing retrieval
- 🤖 LangGraph-based multi-agent workflow
- 🧠 Persistent memory for previous research
- 📈 Single-company equity research reports
- ⚖️ Multi-company comparison reports
- 📝 Automated professional report generation using Gemini AI
- 🌐 Interactive Streamlit web interface
- 💾 Automatic report saving
- ✅ Evaluation agent for validating research completeness

---

# 🎥 Project Demo

A complete working demonstration of the project is available below.

**▶ Watch Demo Video**

[Click here to watch the complete demo](https://drive.google.com/file/d/1c1bSh5OCblLxk4O2OijcugJ-KRrE983s/view?usp=sharing)

The demo showcases:

* Streamlit User Interface
* Single-company financial analysis
* Multi-company comparison
* Long-term memory retrieval
* Previous chat history
* Automatically generated research reports
* Report saving functionality

---

# 📸 Project Screenshots

## 🏠 Home Page

![Home Page](docs/home_page.png)

---

## 📊 Generated Financial Report

![Generated Report](docs/generated_answer_01.png)

---

## 📈 Comparative Financial Analysis

![Comparison Report](docs/generated_answer_02.png)

---

## 🧠 Previous Chat History

![Previous Chats](docs/sidebar_previous_chats.png)

---

# 🌟 Highlights

* 🤖 Multi-Agent Architecture using LangGraph
* 📊 Professional Equity Research Report Generation
* 💹 Live Financial Data Collection
* 📰 Latest Financial News Integration
* 📄 SEC Filing Analysis
* 🧠 Long-Term Memory Retrieval
* 💬 Previous Chat History
* 📈 Multi-Company Comparison
* 📁 Automatic Report Saving
* 🌐 Interactive Streamlit Web Interface

---

# 🤖 Multi-Agent Architecture

The project follows a modular multi-agent architecture built with **LangGraph**.

| Agent | Responsibility |
|--------|----------------|
| Planner Agent | Understands the user query and creates an execution plan |
| Company Symbol Agent | Converts company names into stock symbols |
| Executor Agent | Collects financial information using registered tools |
| Evaluation Agent | Validates collected research data |
| Revision Agent | Handles retries when evaluation fails |
| Report Generator | Generates professional investment reports |
| Memory Agent | Stores completed reports for future retrieval |
| Retrieval Agent | Searches previous reports from memory |

---

# 🛠 Tool Registry

The research agent utilizes multiple specialized tools.

| Tool | Purpose |
|------|----------|
| Company Profile Tool | Fetch company profile |
| Financial Data Tool | Revenue, assets, liabilities, profit |
| News Tool | Latest financial news |
| SEC EDGAR Tool | SEC filings retrieval |
| Company Symbol Tool | Company → Stock ticker |
| Multi Company Symbol Tool | Extract multiple symbols |
| Executor Tool | Execute all research tools |
| Multi Executor Tool | Execute tools for multiple companies |
| Report Generator | Generate investment reports |
| Memory Retrieval Tool | Retrieve previous reports |

---

# 🔄 Workflow

User Query
↓
Planner Agent
↓
Company Symbol Extraction
↓
Financial Research Execution
↓
Evaluation
↓
Revision (if required)
↓
Professional Report Generation
↓
Memory Storage
↓
Display in Streamlit

---

# 📂 Project Structure

```
agent/
evaluation/
graph/
memory/
results/
sec-edgar-filings/
tests/
tools/
docs/

app.py
main.py
requirements.txt
README.md
```

---

# 💻 Technologies Used

- Python
- LangGraph
- Streamlit
- Google Gemini API
- SEC EDGAR
- yFinance
- BeautifulSoup
- Requests
- Markdown

---

# ⚙ Installation

```bash
git clone https://github.com/TanishaKrishnamurthi/zetheta-autonomous-financial-research-agent.git

cd zetheta-autonomous-financial-research-agent

pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

Example:

```
GEMINI_API_KEY=YOUR_API_KEY
TAVILY_API_KEY=YOUR_API_KEY
SEC_USER_NAME=YOUR_NAME
SEC_USER_EMAIL=YOUR_EMAIL
```

A sample template is provided in `.env.example`.

---

# ▶ Running the Project

Start the Streamlit application.

```bash
streamlit run app.py
```

or execute

```bash
python main.py
```
---

# 👩‍💻 Author

**Tanisha Krishnamurthi Kairamkonda**

Lokmanya Tilak College of Engineering

ZeTheta Internship Project – Project 1A

---
