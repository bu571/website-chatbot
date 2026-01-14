# Website Chatbot (RAG Based)

This project is a **Website Chatbot** built using **Retrieval Augmented Generation (RAG)**.  
It intelligently answers user queries by retrieving relevant information from crawled
website content and generating accurate responses using Large Language Models (LLMs).

The system combines **web crawling**, **vector embeddings**, and **semantic search**
to provide context-aware answers.

---

## 🚀 Features
- Website content crawling
- Text preprocessing and chunking
- Embedding generation using LLM embeddings
- Vector database storage with ChromaDB
- Semantic similarity search
- Context-aware question answering
- Modular and extensible architecture

---

## 🛠️ Tech Stack
- **Python**
- **LangChain**
- **ChromaDB**
- **OpenAI / LLM**
- **Flask / FastAPI**
- **Streamlit** (for UI, if enabled)

---

## 📁 Project Structure

```bash
website-chatbot/
│
├── app.py                  # Main application entry point
├── crawler.py              # Website crawling logic
├── embeddings.py           # Embedding creation & vector storage
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
│
├── utils/
│   └── helpers.py          # Utility/helper functions
│
├── config/
│   └── settings.py         # Configuration settings
│
├── sample_data/
│   └── urls.txt            # Sample URLs for crawling
│
├── screenshots/
│   └── demo.png            # Application demo screenshot


## How to Run

```bash
pip install -r requirements.txt
python app.py


## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/bu571/website-chatbot.git
cd website-chatbot

