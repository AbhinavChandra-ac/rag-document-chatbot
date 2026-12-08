import sys
from pathlib import Path

# Make the project root importable and find the sample document
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag import load_document, split_documents, create_vector_store

# Load document
documents = load_document(str(ROOT / "Climatechange.docx"))

# Split document
chunks = split_documents(documents)

print("Total chunks:", len(chunks))

# Create FAISS vector store
vector_store = create_vector_store(chunks)

# Check number of stored vectors
print("Total vectors stored:", vector_store.index.ntotal)
