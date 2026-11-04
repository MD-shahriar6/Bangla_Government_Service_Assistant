import chromadb
from pathlib import Path

# go from this file to chroma_db
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = DATA_DIR = BASE_DIR / "data" / "chroma_db"


COLLECTION_NAME = "government_documents"


def get_collection():
    client = chromadb.PersistentClient(
        path = str(DB_PATH)
    )

    collection = client.get_or_create_collection(
        name = COLLECTION_NAME
    )
    return collection

def store_documents(chunks, embeddings, metadatas, ids):
    collection = get_collection()

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    return collection.count()

