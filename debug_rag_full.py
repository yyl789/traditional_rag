import os
import sys
import asyncio

# Add current directory to sys.path to ensure backend modules can be imported
root_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(root_dir)
sys.path.append(os.path.join(root_dir, "code"))

from backend.model.embedding import get_embedding
from backend.model.vector_store import query_documents

async def debug_full():
    query = "How can I pay my tuition fee?"
    print(f"DEBUG: Testing query: '{query}'")

    # 1. Test Vector Retrieval (pgvector)
    print("\n--- Testing Vector Retrieval (pgvector) ---")
    vec = get_embedding(query, model="bge-m3")
    if not vec:
        print("Warning: Failed to get embedding from Ollama (bge-m3). Trying nomic-embed-text...")
        vec = get_embedding(query, model="nomic-embed-text")

    if not vec:
        print("CRITICAL ERROR: Failed to get embedding from Ollama.")
    else:
        print(f"Embedding generated (len={len(vec)}). Querying pgvector 'public' collection...")
        results = query_documents("public", [vec], n_results=3)
        if not results or not results.get('documents'):
            print("No documents returned from pgvector.")
        else:
            docs = results.get('documents', [[]])[0]
            metas = results.get('metadatas', [[]])[0]
            distances = results.get('distances', [[]])[0]
            print(f"Found {len(docs)} documents.")
            for i in range(len(docs)):
                print(f"  [Vector Result {i+1}] Score: {1-distances[i]:.4f} | Source: {metas[i].get('source', 'Unknown')}")

    # Traditional vanilla RAG uses a single vector retrieval path.
    print("\nDone: only vector retrieval is used in this debug script.")

if __name__ == "__main__":
    asyncio.run(debug_full())
