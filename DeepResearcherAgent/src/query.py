from sentence_transformers import SentenceTransformer
import faiss

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
INDEX_FILE = "embeddings/index.faiss"

def query_search(user_query, k=5):  # fetch top 5 docs
    model = SentenceTransformer(MODEL_NAME)
    index = faiss.read_index(INDEX_FILE)

    query_embedding = model.encode([user_query])
    D, I = index.search(query_embedding, k)  # top-k docs
    return I[0], D[0]  # return indices + distances
