import sys
from pathlib import Path

# Make the project root importable and find the sample document
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag import load_document, split_documents, create_vector_store

# Load and split document
documents = load_document(str(ROOT / "Climatechange.docx"))
chunks = split_documents(documents)

# Create vector store
vector_store = create_vector_store(chunks)

# Create retriever
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 4}
)
# Ask a question
question = "What is the main topic discussed in this document?"

# Retrieve relevant chunks
retrieved_docs = retriever.invoke(question)

# Display retrieved chunks
for i, doc in enumerate(retrieved_docs):

    print(f"\n RETRIEVED CHUNK {i + 1} ")

    print(doc.page_content[:500])

    print("Metadata:", doc.metadata)
