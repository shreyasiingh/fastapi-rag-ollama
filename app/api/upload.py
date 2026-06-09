import os

from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS

from app.ingestion.extractor import (
    extract_pdf_text,
    extract_docx_text
)

from app.ingestion.chunker import (
    chunk_text
)

from app.rag.store import embeddings

router = APIRouter()

UPLOAD_DIR = "uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...)
):

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    if file.filename.endswith(".pdf"):

        text = extract_pdf_text(file_path)

    elif file.filename.endswith(".docx"):

        text = extract_docx_text(file_path)

    else:

        return {
            "error": "Unsupported file type"
        }

    chunks = chunk_text(text)

    print("\n========== CHUNKS ==========\n")

    for i, chunk in enumerate(chunks):

        print(f"\n----- Chunk {i+1} -----\n")

        print(chunk)

        print("\n============================\n")

    documents = []

    for chunk in chunks:

        documents.append(
            Document(
                page_content=chunk
            )
        )

    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    vector_store.save_local(
        "faiss_db"
    )

    return {
        "message": "Document uploaded successfully",
        "chunks": len(chunks)
    }