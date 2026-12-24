# Ask My Notes

Upload a PDF, ask a question and get an answer with page citations. If the retrieved notes don't contain the answer, the app is instructed to say so.

**Live demo:**  https://ask-my-notes-uc6caxehnugbtgzuhinjhi.streamlit.app/

## How it works

1. PyMuPDF extracts text page by page, which is split into overlapping chunks.
2. `all-MiniLM-L6-v2` embeds the chunks and the question.
3. The 4 most similar chunks are sent to Gemini (`gemini-3.5-flash-lite`), which answers using them.

## Run it

```bash
pip install -r requirements.txt
set GEMINI_API_KEY=your_key      # Windows cmd
python -m streamlit run app.py
```

Text-based PDFs only; scanned pages are not supported. Retrieved text is sent to the Gemini API.

## Retrieval evaluation

20 questions on one 18-page set of virtualization notes. A hit means the labelled answer page is among the top k chunks.

| Chunk size / overlap (characters) | Chunks | Hit@1 | Hit@3 |
|---|---|---|---|
| 400 / 80 | 58 | 65% | 90% |
| 800 / 150 (used) | 36 | 75% | 95% |
| 1200 / 200 | 21 | 80% | 95% |

**Choice:** 800 / 150. The 1200 setting scored only one question higher at Hit@1, and its longer chunks risk being cut off by the embedding model's 256-token limit.

**Limitations:** the test set is small, covers a single document and was drafted with AI help. It measures retrieval only, not the correctness of the generated answers.
