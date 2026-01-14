from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
import os

VECTOR_DB_PATH = "data/chroma_db"

def get_answer(query: str):
    embeddings = OpenAIEmbeddings()

    vectordb = Chroma(
        persist_directory=VECTOR_DB_PATH,
        embedding_function=embeddings
    )

    retriever = vectordb.as_retriever()

    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant. Answer based on the context."),
        ("human", "{question}")
    ])

    docs = retriever.invoke(query)

    context = "\n".join([doc.page_content for doc in docs])

    response = llm.invoke(
        prompt.format_messages(
            question=query + "\n\nContext:\n" + context
        )
    )

    return response.content
