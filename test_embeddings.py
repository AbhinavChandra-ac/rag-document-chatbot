from rag import load_document, split_documents, get_embedding_model

embedding_model = get_embedding_model()

documents = load_document("Climatechange.docx")

chunks = split_documents(documents)

print("Total chunks:", len(chunks))

texts = [chunk.page_content for chunk in chunks]

print("Starting document embedding...", flush=True)

vectors = embedding_model.embed_documents(texts)

print("Document embeddings generated!", flush=True)

print("Number of vectors:", len(vectors))
print("Vector dimensions:", len(vectors[0]))