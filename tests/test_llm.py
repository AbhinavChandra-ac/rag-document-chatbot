import sys
from pathlib import Path

# Make the project root importable
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag import get_llm

llm = get_llm()

print("Testing Gemini LLM...", flush=True)

try:

    response = llm.invoke(
        "Explain climate change in two sentences."
    )

    print("Gemini responded successfully!", flush=True)
    print(response.content)

except Exception as e:

    print("An error occurred:", e)
