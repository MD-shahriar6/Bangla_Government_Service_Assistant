from agent import run_agent

quistion = "Python-এ কীভাবে একটি loop লিখতে হয়?"

result = run_agent(quistion)

print("\nAnswer:\n")
print(result["answer"])

print("\nsource:\n")
for source in result["sources"]:
    print(source["title"], "-", source["url"])

