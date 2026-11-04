from pathlib import Path

from chunker import split_text
from embedder import generate_embeddings
from vectorstore import store_documents


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def ingest_document(file_name, source, title):

    # Read document
    file_path = DATA_DIR / file_name
    text = file_path.read_text(encoding="utf-8")


    # Split text into chunks
    chunks = split_text(text)


    # Generate embeddings
    embeddings = generate_embeddings(chunks)


    # Prepare metadata and IDs
    metadatas = [
        {
            "source": source,
            "title": title
        }
        for _ in chunks
    ]

    ids = [
        f"{file_path.stem}_{i}"
        for i in range(len(chunks))
    ]

    # Store in ChromaDB
    total_documents = store_documents(
        chunks=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )

    print(f"Ingestion completed: {title}")
    print(f"Total chunks: {len(chunks)}")
    print(f"Total documents in DB: {total_documents}")


if __name__ == "__main__":
    ingest_document(
        file_name="passport_instructions.txt",
        source="https://www.epassport.gov.bd/instructions/instructions",
        title="E-Passport Instructions"
    )