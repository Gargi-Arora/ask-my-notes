import csv
from chunker import load_chunks
from search import model

with open("questions.csv", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

questions = model.encode([r["question"] for r in rows], normalize_embeddings=True)

for size, overlap in [(400, 80), (800, 150), (1200, 200)]:
    chunks = load_chunks("notes.pdf", size, overlap)
    vectors = model.encode([c["text"] for c in chunks], normalize_embeddings=True)
    print(f"\nsize={size}, chunks={len(chunks)}")
    for k in (1, 3):
        hits = 0
        for row, q in zip(rows, questions):
            best = (vectors @ q).argsort()[::-1][:k]
            hits += int(row["page"]) in [chunks[i]["page"] for i in best]
        print(f"  Hit rate@{k}: {hits}/{len(rows)} = {hits / len(rows):.0%}")