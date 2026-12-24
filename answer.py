from google import genai
from search import search

client = genai.Client()

while True:
    question = input("\nAsk (or press Enter to quit): ")
    if not question:
        break
    context = "\n\n".join(f"[Page {c['page']}] {c['text']}" for _, c in search(question, k=4))
    prompt = f"""Answer using only the notes below. Cite pages like (p. 2).
If the notes don't contain the answer, say "Not found in your notes."

Notes:
{context}

Question: {question}"""
    reply = client.interactions.create(model="gemini-3.5-flash-lite", input=prompt)
    print("\n" + reply.output_text)