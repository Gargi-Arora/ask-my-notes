import pymupdf

def load_chunks(path, size=800, overlap=150):
    chunks = []
    with pymupdf.open(path) as doc:
        for page_no, page in enumerate(doc, start=1):
            text = " ".join(page.get_text().split())
            for start in range(0, len(text), size - overlap):
                chunks.append({"page": page_no, "text": text[start:start + size]})
    return chunks

if __name__ == "__main__":
    chunks = load_chunks("notes.pdf")
    print(len(chunks), "chunks")