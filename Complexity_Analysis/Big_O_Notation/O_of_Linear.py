def find_docs(docs,target):
    for doc in docs:
        if doc == target:
            return True
    else:
        return False

documents = ["Aarav", "Ananya", "Arjun", "Kabir", "Meera", "Priya", "Rohan", "Simran"]

target_doc = "Arjun"

result = find_docs(documents,target_doc)

if result:
    print("Document is Found!")
else:
    print("Not Found this document!")








