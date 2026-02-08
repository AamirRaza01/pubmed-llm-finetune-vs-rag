import pandas as pd
import numpy as np
import faiss
import pickle
from sentence_transformers import SentenceTransformer

# Load PubMed data
df = pd.read_csv("data/pubmed_sample.csv")

documents = [
    f"{row['title']}. {row['abstract']}"
    for _, row in df.iterrows()
]

print(f"Loaded {len(documents)} documents")

# Embedding model (lightweight, local)
embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

embeddings = embedder.encode(
    documents,
    convert_to_numpy=True,
    show_progress_bar=True
)

# Build FAISS index
dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(embeddings)

# Save index and docs
faiss.write_index(index, "retrieval/pubmed.index")
with open("retrieval/docs.pkl", "wb") as f:
    pickle.dump(documents, f)

print("✅ FAISS index built and saved")
