from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen3:4b",
    temperature=0
)

response = llm.invoke(
    "What is 2 + 2? Reply with only the answer."
)

print(response.content)