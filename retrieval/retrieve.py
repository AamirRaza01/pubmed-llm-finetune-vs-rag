import faiss
import pickle
from sentence_transformers import SentenceTransformer
import numpy as np

# Load index and documents
index = faiss.read_index("retrieval/pubmed.index")
with open("retrieval/docs.pkl", "rb") as f:
    documents = pickle.load(f)

embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def retrieve_context(query, top_k=2):
    q_emb = embedder.encode([query], convert_to_numpy=True)
    distances, indices = index.search(q_emb, top_k)
    return [documents[i] for i in indices[0]]

if __name__ == "__main__":
    query = "What genes are involved in cancer progression?"
    context = retrieve_context(query)
    print("\n".join(context))
