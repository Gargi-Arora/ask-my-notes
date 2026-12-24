from sentence_transformers import SentenceTransformer
from chunker import load_chunks

chunks = load_chunks("notes.pdf")
model = SentenceTransformer("all-MiniLM-L6-v2")
vectors = model.encode([c["text"] for c in chunks], normalize_embeddings=True)

def search(question, k=3):
    q = model.encode(question, normalize_embeddings=True)
    scores = vectors @ q
    best = scores.argsort()[::-1][:k]
    return [(float(scores[i]), chunks[i]) for i in best]