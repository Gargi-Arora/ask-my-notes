import os
import tempfile
import streamlit as st
from google import genai
from sentence_transformers import SentenceTransformer
from chunker import load_chunks

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

@st.cache_data
def index_pdf(data):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "upload.pdf")
        with open(path, "wb") as f:
            f.write(data)
        chunks = load_chunks(path)
    if not chunks:
        return [], None
    vectors = load_model().encode([c["text"] for c in chunks], normalize_embeddings=True)
    return chunks, vectors

st.title("Ask My Notes")
st.caption("Don't upload personal documents. Text is sent to Google's Gemini API.")
file = st.file_uploader("Upload a PDF", type="pdf")

if file:
    chunks, vectors = index_pdf(file.getvalue())
    if not chunks:
        st.error("No text found. This PDF is probably scanned.")
        st.stop()

    question = st.text_input("Ask a question")
    if question:
        q = load_model().encode(question, normalize_embeddings=True)
        best = (vectors @ q).argsort()[::-1][:4]
        context = "\n\n".join(f"[Page {chunks[i]['page']}] {chunks[i]['text']}" for i in best)
        prompt = f"""Answer using only the notes below. Cite pages like (p. 2).
If the notes don't contain the answer, say "Not found in your notes."

Notes:
{context}

Question: {question}"""
        with st.spinner("Asking Gemini..."):
            client = genai.Client(http_options={"timeout": 60000})
            reply = client.interactions.create(model="gemini-3.5-flash-lite", input=prompt)
        st.write(reply.output_text)

        with st.expander("Sources used"):
            for i in best:
                st.markdown(f"**Page {chunks[i]['page']}**")
                st.text(chunks[i]["text"])
