import sys
from pathlib import Path

# Make the project root importable and find the sample document
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag import (
    load_document,
    split_documents,
    create_vector_store,
    get_answer
)

print("STEP 1: Loading document", flush=True)

documents = load_document(str(ROOT / "Climatechange.docx"))

print("STEP 2: Splitting document", flush=True)

chunks = split_documents(documents)

print("Total chunks:", len(chunks), flush=True)

print("STEP 3: Creating vector store", flush=True)

vector_store = create_vector_store(chunks)

print("STEP 4: Vector store created", flush=True)

question = "What is the main topic discussed in this document?"

print("STEP 5: Calling get_answer()", flush=True)

answer, relevant_documents = get_answer(
    question,
    vector_store
)

print("STEP 6: Answer generated!", flush=True)

print(answer)
