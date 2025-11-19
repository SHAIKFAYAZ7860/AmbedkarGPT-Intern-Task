# AmbedkarGPT-Intern-Task

This repository contains my submission for **Kalpit Pvt Ltd, UK – AI Intern Hiring : Assignment 1 (Phase 1 – Core Skills Evaluation)**.

The task was to build a **local command-line Q&A system** based on an excerpt from Dr. B.R. Ambedkar's “Annihilation of Caste”, using a Retrieval-Augmented Generation (RAG) pipeline.

Everything runs **100% locally** — no API keys, no cloud services, no paid tools.

---

## 📘 Project Overview

The Q&A system works as follows:

1. Loads text from **speech.txt**  
2. Splits the text into manageable chunks  
3. Creates embeddings using **sentence-transformers/all-MiniLM-L6-v2**  
4. Stores the embeddings in **ChromaDB (local vector database)**  
5. Retrieves relevant chunks based on user questions  
6. Uses **Mistral 7B (Ollama)** to generate accurate answers  
7. Runs entirely in the terminal

This project demonstrates working knowledge of:

- **LangChain RAG pipeline**
- **Embeddings**
- **Vector stores**
- **LLM retrieval chains**
- **Local LLM inference with Ollama**

---

## 🛠️ Tech Stack

| Component | Tool |
|----------|------|
| Programming Language | Python 3.8+ |
| Embeddings | HuggingFace - all-MiniLM-L6-v2 |
| Vector Store | ChromaDB |
| Framework | LangChain + LangChain Community |
| LLM | Mistral 7B (via Ollama) |
| Interface | Command Line Application |

---

## 📁 Project Structure

```
AmbedkarGPT-Intern-Task/
│── main.py
│── speech.txt
│── requirements.txt
│── README.md
│── db/                  # Auto-created by ChromaDB
│── venv/                # Local virtual environment
```

---

## 🚀 Setup Instructions

### 1️⃣ Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Install Ollama (Windows)
Download from:
https://ollama.com/download

Then pull the Mistral model:
```bash
ollama pull mistral
```

---

## ▶️ Running the Application

Run the program:

```bash
python main.py
```

You will see:

```
Ask any question about the speech. Type 'exit' to quit.

You:
```

Examples you can try:

```
What is the real remedy mentioned in the speech?
What is the real enemy according to Ambedkar?
Why is belief in the shastras a problem?
Explain the caste problem described in the speech.
```

Type `exit` to quit.

---

## 📄 How It Works (RAG Pipeline)

### 🔹 Step 1 — Load Document  
Using `TextLoader` from LangChain Community.

### 🔹 Step 2 — Split Text  
Using `CharacterTextSplitter`.

### 🔹 Step 3 — Create Embeddings  
Using `all-MiniLM-L6-v2` transformer.

### 🔹 Step 4 — Store in Vector DB  
Using **ChromaDB** with persistence.

### 🔹 Step 5 — Retrieve Chunks  
Using similarity search for user queries.

### 🔹 Step 6 — Generate Answer  
Using **Mistral 7B (Ollama)** with retrieved context.

---

## 📦 Dependencies

See `requirements.txt`:

```
langchain
langchain-community
langchain-text-splitters
chromadb
sentence-transformers
torch
pydantic
ollama
```

---

## 📬 Submission

This repository is my completed submission for  
**Kalpit Pvt Ltd, UK – AI Intern Hiring Assignment 1**.

---

## 🙏 Acknowledgements

- Dr. B.R. Ambedkar’s excerpt from “Annihilation of Caste”
- LangChain community
- ChromaDB
- HuggingFace
- Ollama Team

---

### ⭐ Thank you for reviewing my project!
