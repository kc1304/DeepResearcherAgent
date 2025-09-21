from sentence_transformers import SentenceTransformer
import faiss
import os

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_SIZE = 384  

def build_index(doc_dir="data", index_file="embeddings/index.faiss"):
    model = SentenceTransformer(MODEL_NAME)
    texts = []

    # Load text files
    for fname in os.listdir(doc_dir):
        with open(os.path.join(doc_dir, fname), "r", encoding="utf-8") as f:
            texts.append(f.read())

    # Generate embeddings
    embeddings = model.encode(texts)

    # Store in FAISS index
    index = faiss.IndexFlatL2(EMBEDDING_SIZE)
    index.add(embeddings)

    faiss.write_index(index, index_file)
    print(f"Index saved at {index_file}")

if __name__ == "__main__":
    build_index()
