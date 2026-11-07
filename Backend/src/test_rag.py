from rag_pipeline import run_rag_pipeline


question = "১৮ বছরের নিম্নের আবেদনকারীর মেয়াদ কত হবে এবং কত পৃষ্ঠার পাসপোর্ট হবে?"

result = run_rag_pipeline(question)

print("\nAnswer:\n")
print(result["answer"])

print("\nSources:\n")

for source in result["sources"]:
    print(source["title"], "-", source["url"])