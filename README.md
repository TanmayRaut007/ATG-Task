# Pure RAG Question Answering System (No OpenAI)

## Tech Stack
- FastAPI
- SentenceTransformers
- FAISS
- FLAN-T5 (open-source LLM)

## Run
pip install -r requirements.txt
uvicorn app.main:app --reload

## APIs
POST /upload
POST /ask
