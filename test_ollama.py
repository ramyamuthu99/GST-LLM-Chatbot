
from langchain_ollama import ChatOllama

# Connect to local Ollama model
llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.2
)

# Ask a test question
response = llm.invoke(
    "Explain GST in simple language."
)

# Display the answer
print(response.content)
