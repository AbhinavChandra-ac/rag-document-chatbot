import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI

from langchain_community.vectorstores import FAISS

from langchain_core.prompts import ChatPromptTemplate

# Load .env from the project folder, not from wherever the app is started.
load_dotenv(Path(__file__).parent / ".env")

# Created only on first use, so loading/splitting works without an API key.
@lru_cache(maxsize=1)
def get_llm():
    return ChatGoogleGenerativeAI(model='gemini-4-hydrogen')


@lru_cache(maxsize=1)
def get_embedding_model():
    return GoogleGenerativeAIEmbeddings(model='gemini-embedding-001')

# Loading the document
def load_document(file_path):

    extension = os.path.splitext(file_path)[1].lower() # This splitext splits the document to 
                                                       # its filename and filetype and stores in a tuple and I want filetype which is at index 1
    if extension == ".pdf":

        loader = PyPDFLoader(file_path)

    elif extension == ".md":

        loader = TextLoader(
            file_path,
            encoding="utf-8"
        )

    elif extension == ".docx":

        loader = Docx2txtLoader(file_path)

    else:

        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    documents = loader.load()

    if not documents:
        raise ValueError("No content found in the document.")

    return documents

#Splitting documents into chunks
def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        
    )

    chunks = splitter.split_documents(documents)

    if not chunks:
        raise ValueError("Document could not be split into chunks.")

    return chunks

# Creating vector store
def create_vector_store(chunks):

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=get_embedding_model()
    )

    return vector_store

# Ingestion pipeline 
def build_rag_pipeline(file_path):

    documents = load_document(file_path)

    chunks = split_documents(documents)

    vector_store = create_vector_store(chunks)

    return vector_store, len(documents), len(chunks)

# Question and answer
def get_answer(question, vector_store):

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    relevant_documents = retriever.invoke(question)

    if not relevant_documents:
        return "No relevant information found.", []

    context = "\n\n".join(
        document.page_content
        for document in relevant_documents
    )

    prompt = ChatPromptTemplate.from_template(
        """
        You are a helpful document question-answering assistant.

        Answer using ONLY the provided context.
        If the answer is not in the context, say:
        "I could not find that in the document."

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    formatted_prompt = prompt.invoke({
        "context": context,
        "question": question
    })

    response = get_llm().invoke(formatted_prompt)

    return response.text, relevant_documents
