# Autonomous Research Agent 🤖🔍

An autonomous AI agent built with **LangGraph** and **LangChain** designed to perform comprehensive research on any given topic. It mimics a human research process by planning, searching the web, synthesizing information, and writing a final, structured report.

---

## Features

* **Dynamic Planning**: Creates a step-by-step research plan before execution.
* **Web-Enabled**: Integrates with search tools (Google Search) to gather up-to-date information.
* **Iterative Synthesis**: Reflects on gathered information and refines its search queries to dig deeper.
* **Structured Output**: Generates a final, comprehensive report based on its findings.
* **Stateful & Cyclic**: Uses LangGraph to manage a complex, multi-step agentic workflow.

---

## Tech Stack

* **Python 3.10+**
* **LangGraph**: For building the stateful, multi-agent graph.
* **LangChain**: For core components, tool integrations, and LLM wrappers.
* **Groq**: For the core reasoning and generation models.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/saza-dev/Autonomous-Research-Agent.git
cd Autonomous-Research-Agent
````

### 2\. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

### 3\. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4\. Set Up Environment Variables

Create a `.env` file in the root of the project and add your API keys:

```
GROQ_API_KEY="..."
```

To run the agent:

```bash
streamlit run main.py
```


AI & Machine Learning
"What are the latest advances in large language models?"
"Explain how transformer architectures work in deep learning"
"What is retrieval-augmented generation (RAG) and how does it improve AI systems?"
"What are the current challenges in AI safety and alignment?"
Science & Technology
"What are the recent breakthroughs in quantum computing?"
"How does CRISPR gene editing work and what are its applications?"
"What is the current state of fusion energy research?"
"Explain the latest developments in battery technology for electric vehicles"

Health & Medicine
"What are the most promising cancer immunotherapy treatments?"
"How do mRNA vaccines work?"
"What is the relationship between gut microbiome and mental health?"
"What are the latest treatments for Alzheimer's disease?"
Climate & Environment
"What are the most effective carbon capture technologies?"
"How does climate change affect ocean ecosystems?"
"What are the latest renewable energy innovations?"
"Explain the concept of circular economy and its implementation"