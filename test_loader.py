import os
from rag import load_document

# Givig the path of test file
file_path = "Climatechange.docx"

# Checking fle extension
extension = os.path.splitext(file_path)[1].lower()
print("The filetype is : ", extension)

# Calling the function
documents = load_document(file_path)

print("Document loaded")
print("Number of documents: ", len(documents))

print("Extracted content:")
print(documents[0].page_content[:500])
print("\nMetadata: ")
print(documents[0].metadata)