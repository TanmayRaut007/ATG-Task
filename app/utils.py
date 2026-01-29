from PyPDF2 import PdfReader

def load_document(path: str) -> str:
    if path.endswith(".txt"):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    if path.endswith(".pdf"):
        reader = PdfReader(path)
        return "\n".join(p.extract_text() for p in reader.pages)

    raise ValueError("Unsupported file format")


def chunk_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        chunks.append(text[start:start+chunk_size])
        start += chunk_size - overlap

    return chunks
