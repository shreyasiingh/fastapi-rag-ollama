import os

from langchain_community.vectorstores import FAISS

from app.rag.store import embeddings


def retrieve_chunks(question: str):

    if not os.path.exists("faiss_db"):
        return []

    vector_store = FAISS.load_local(
        "faiss_db",
        embeddings,
        allow_dangerous_deserialization=True
    )

    results = vector_store.similarity_search(
        question,
        k=5
    )

    print("\n========== RETRIEVED CHUNKS ==========\n")

    for i, doc in enumerate(results):
        print(f"\n----- Retrieved Chunk {i+1} -----\n")
        print(doc.page_content)
        print("\n============================")

    return [
        doc.page_content
        for doc in results
    ]