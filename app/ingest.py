from sentence_transformers import SentenceTransformer
from app.utils import load_document, chunk_text
from app.vector_store import VectorStore

embedder = SentenceTransformer("all-MiniLM-L6-v2")
vector_store = VectorStore(dim=384)

def ingest_document(path: str):
    text = load_document(path)
    chunks = chunk_text(text)

    embeddings = embedder.encode(chunks)
    vector_store.add(embeddings, chunks)

    print(f"Ingested {len(chunks)} chunks")
