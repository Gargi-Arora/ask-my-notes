import csv
from search import search

with open("questions.csv", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

for k in (1, 3, 5):
    hits = sum(int(r["page"]) in [c["page"] for _, c in search(r["question"], k)] for r in rows)
    print(f"Hit rate@{k}: {hits}/{len(rows)} = {hits / len(rows):.0%}")