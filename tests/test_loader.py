import os
import sys
from pathlib import Path

# Make the project root importable and find the sample document
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag import load_document

# Giving the path of test file
file_path = str(ROOT / "Climatechange.docx")

# Checking file extension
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
