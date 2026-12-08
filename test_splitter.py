
from rag import load_document, split_documents

# Load document
file_path = "Climatechange.docx"

documents = load_document(file_path)

print("Original number of documents:", len(documents))

# Splitting documents
chunks = split_documents(documents)

print("\nTotal chunks created:", len(chunks))

# Display first 3 chunks
for i, chunk in enumerate(chunks[:3]):

    print(f"\n CHUNK {i + 1} ")

    print(chunk.page_content)

    print("Metadata:", chunk.metadata)
