from retriever import retrieve_documents
from generator import generate_answer


def run_rag_pipeline(question: str):

    # step 1: Retrieve relevant documents
    retrieved_docs = retrieve_documents(question)


    # step 2: Generate answer using retrieved documents
    result = generate_answer(
        question = question, 
        retrieved_docs = retrieved_docs
    )

    # step 3: return final ans
    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }