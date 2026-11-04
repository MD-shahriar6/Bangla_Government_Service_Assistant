from retriever import retrieve_documents

question = "ই-পাসপোর্টের জন্য কীভাবে আবেদন করতে হয়?"

results = retrieve_documents(question)

for i, doc in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Title:", doc["title"])
    print("Text:", doc["text"])
    print("Source:", doc["source"])
    print("Distance:", doc["distance"])