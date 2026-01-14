import streamlit as st
from crawler import crawl_website
from embeddings import create_vector_store
from qa_chain import get_answer
from dotenv import load_dotenv
import os


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="Website Chatbot")

st.title("🌐 Website-Based AI Chatbot")


DEFAULT_URL = "https://example.com"
url = st.text_input("Enter Website URL", value=DEFAULT_URL)


if st.button("Index Website"):
    with st.spinner("Crawling and indexing website..."):
        try:
            documents = crawl_website(url)
            create_vector_store(documents)
            st.success("✅ Website indexed successfully!")
        except Exception as e:
            st.error(f"❌ Error while indexing website: {e}")

st.divider()

query = st.text_input("Ask a question related to the website")

if query:
    try:
        answer = get_answer(query)
        st.success(answer)
    except Exception as e:
        st.error("⚠️ AI service temporarily unavailable. Please try later.")
