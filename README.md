# 🌐 Website-Based AI Chatbot (RAG Application)

## 📌 Project Overview
This project is a **Website-Based AI Chatbot** built using **Python, Streamlit, and LangChain**.  
The chatbot crawls any given website, converts its content into vector embeddings, stores them in a vector database, and answers user queries using **Retrieval-Augmented Generation (RAG)**.

This project demonstrates real-world usage of **LLMs, embeddings, vector databases, and production-grade error handling**, making it suitable for real-world AI applications.

---

## ⚠️ API Limitation & Error Handling Note
Due to OpenAI API quota limitations or temporary API unavailability, the application displays a **graceful error message** instead of crashing.  

This demonstrates **production-grade error handling**, ensuring:
- Application stability  
- Better user experience  
- Safe handling of external AI service failures  

---

## 🚀 Features
- 🌍 Crawl and extract website content dynamically
- 🧠 Convert website content into vector embeddings
- 📦 Store embeddings in Chroma vector database
- 🤖 Answer user questions using Retrieval-Augmented Generation (RAG)
- 🛡️ Robust error handling for API failures and rate limits
- 🖥️ Clean and interactive Streamlit UI

---

## 🧠 Architecture (RAG Pipeline)
1. User provides a website URL  
2. Website content is crawled and cleaned  
3. Text is converted into vector embeddings  
4. Embeddings are stored in a Chroma vector database  
5. User queries are embedded and matched using similarity search  
6. Relevant context is passed to the LLM to generate accurate answers  

---

## 🛠️ Tech Stack
- **Frontend:** Streamlit  
- **Backend:** Python  
- **LLM Framework:** LangChain  
- **Vector Database:** Chroma  
- **Embeddings & LLM:** OpenAI API  
- **Environment Management:** python-dotenv  

---

## ▶️ How to Run the Project

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the Streamlit application
streamlit run app.py

