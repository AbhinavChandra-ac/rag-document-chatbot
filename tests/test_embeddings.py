import sys
from pathlib import Path

# Make the project root importable and find the sample document
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag import load_document, split_documents, get_embedding_model

embedding_model = get_embedding_model()

documents = load_document(str(ROOT / "Climatechange.docx"))

chunks = split_documents(documents)

print("Total chunks:", len(chunks))

texts = [chunk.page_content for chunk in chunks]

print("Starting document embedding...", flush=True)

vectors = embedding_model.embed_documents(texts)

print("Document embeddings generated!", flush=True)

print("Number of vectors:", len(vectors))
print("Vector dimensions:", len(vectors[0]))
