from fastapi import FastAPI, UploadFile, BackgroundTasks, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from sentence_transformers import SentenceTransformer
from app.ingest import ingest_document, vector_store
from app.models import QuestionRequest, AnswerResponse
import os

app = FastAPI()
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

embedder = SentenceTransformer("all-MiniLM-L6-v2")


@app.post("/upload")
async def upload(file: UploadFile, background_tasks: BackgroundTasks):
    path = os.path.join(UPLOAD_DIR, file.filename)
    with open(path, "wb") as f:
        f.write(await file.read())

    background_tasks.add_task(ingest_document, path)
    return {"status": "Document ingestion started"}


@app.post("/ask", response_model=AnswerResponse)
@limiter.limit("5/minute")
def ask(request: Request, req: QuestionRequest):
    query_embedding = embedder.encode(req.question)
    answers, similarity = vector_store.search(query_embedding)

    return {
        "answers": answers,
        "similarity": similarity
    }
