# Document RAG Chatbot

A simple RAG (Retrieval-Augmented Generation) app: upload a PDF, Markdown or Word
document, and ask questions about it. Answers come only from the uploaded document,
and the retrieved source chunks are shown with each answer.

## How it works

1. **Load** the document (`PyPDFLoader` / `TextLoader` / `Docx2txtLoader`)
2. **Split** it into overlapping chunks (`RecursiveCharacterTextSplitter`)
3. **Embed** the chunks and store them in a FAISS vector index
4. **Retrieve** the 4 most similar chunks for a question
5. **Answer** with Gemini, using only the retrieved context

## Project structure

```
app.py                Streamlit UI (upload, process, ask, show sources)
rag.py                Pipeline: load -> split -> embed -> retrieve -> answer
test_*.py             Small scripts to test each stage step by step
Climatechange.docx    Sample document
requirements.txt      Pinned dependencies
```

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Create a `.env` file in this folder with your Google API key:

```
GOOGLE_API_KEY=your_key_here
```

Get a key from [Google AI Studio](https://aistudio.google.com/apikey).

## Run

```bash
streamlit run app.py
```

Then open the URL Streamlit prints, upload a document, click **Process Document**,
and ask a question.

## Notes

- The Gemini free tier limits embeddings to 100 requests per minute. A longer
  document can use most of that budget in one run, so avoid re-processing the same
  document back-to-back (wait ~1 minute if you hit a `429 RESOURCE_EXHAUSTED` error).
- Supported file types: `.pdf`, `.md`, `.docx`.
