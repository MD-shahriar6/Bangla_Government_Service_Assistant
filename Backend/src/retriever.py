from embedder import generate_embeddings
from vectorstore import get_collection


def retrieve_documents(question: str, top_k: int = 3):

    # Genarate qusition embedding
    query_embedding = generate_embeddings([question])

    # Get Chroma collection 
    collection = get_collection()

    # Search relevant chunk
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k
    )

    # Prepare retirved documents
    retrieved_docs = []

    for i in range(len(results["documents"][0])):

        retrieved_docs.append({
            "text": results["documents"][0][i],
            "source": results["metadatas"][0][i]["source"],
            "title": results["metadatas"][0][i]["title"],
            "distance": results["distances"][0][i]
        })
        
    return retrieved_docs