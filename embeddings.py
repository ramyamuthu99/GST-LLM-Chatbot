
from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS

# 1. Define the folders
chunks_folder = Path("chunks")
vectorstore_folder = "vectorstore"

# 2. Connect to the Ollama embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# 3. Read all chunk files
documents = []

chunk_files = list(chunks_folder.glob("*.txt"))

for chunk_file in chunk_files:

    with open(chunk_file, "r", encoding="utf-8") as file:
        content = file.read()

    # Store text and source filename
    document = Document(
        page_content=content,
        metadata={
            "source": chunk_file.name
        }
    )

    documents.append(document)

print("Total documents loaded:", len(documents))

# 4. Convert text chunks into embeddings
print("\nCreating embeddings...")

db = FAISS.from_documents(
    documents,
    embeddings
)

# 5. Save the vector database locally
db.save_local(vectorstore_folder)

print("\nEmbeddings created successfully!")
print("FAISS vector database saved!")
