from generator import generate_answer
from retriever import retrieve_documents

question = "১৮ বছরের নিম্নের আবেদনকারীর মেয়াদ কত হবে এবং কত পৃষ্ঠার পাসপোর্ট হবে?"

retrieved_docs = retrieve_documents(question)

result = generate_answer(question, retrieved_docs)

print("llm ans:\n\n", result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(source["title"],"-", source["url"])