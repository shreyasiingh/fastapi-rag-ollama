from langchain_experimental.text_splitter import SemanticChunker

from langchain_huggingface import HuggingFaceEmbeddings


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def chunk_text(text: str):

    splitter = SemanticChunker(
        embedding_model
    )

    chunks = splitter.split_text(text)

    return chunks