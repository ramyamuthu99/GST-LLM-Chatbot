
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

# 1. Connect to the embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# 2. Load the saved FAISS database
db = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

print("FAISS database loaded successfully!")

# 3. Ask a question
question = input("\nEnter your GST question: ")

# 4. Search for the 3 most relevant chunks
results = db.similarity_search(
    question,
    k=3
)

# 5. Display the retrieved information
print("\nRelevant GST information:\n")

for i, document in enumerate(results, start=1):

    print(f"\n----- Result {i} -----")

    print("Source:", document.metadata["source"])

    print("Content:")
    print(document.page_content)

    print("-" * 50)
