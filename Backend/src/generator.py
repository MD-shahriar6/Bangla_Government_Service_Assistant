from google import genai
from dotenv import load_dotenv


load_dotenv()

client = genai.Client()


def generate_answer(question: str, retrieved_docs: list, model: str = "gemini-3.8-flash"):

    # Prepare contaxt form retrived documents
    context = "\n\n".join(
        doc["text"] for doc in retrieved_docs
    )

    # System instruction
    prompt = f"""
You are a Bangladesh Government-Service Assistant.

Answer the user's question using ONLY the provided context.

Rules:
1. Do not use outside knowledge.
2. If the context does not contain the answer, say:
   "দুঃখিত, প্রদত্ত তথ্য থেকে এই প্রশ্নের উত্তর দিতে পারছি না।"
3. Answer in the same language as the user's question.
4. Give a clear and simple answer.

Context:
{context}

User Question:
{question}

Answer:
"""

    
    # Genarate answer using Gemni
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config={
            "temperature": 0
        }
    )

    answer = response.text


    # Extract sorce form retrieved socuments
    sources = []

    for doc in retrieved_docs:
        source = {
            "title": doc["title"],
            "url": doc["source"]
        }

        if source not in sources:
            sources.append(source)

    return {
        "answer": answer,
        "sources": sources
    }