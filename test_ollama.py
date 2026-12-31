
import ollama

# Test chat model
response = ollama.chat(
    model="qwen2.5:7b",
    messages=[
        {
            "role": "user",
            "content": "Explain Retrieval Augmented Generation in simple terms."
        }
    ]
)

print("\nCHAT RESPONSE:")
print(response["message"]["content"])

# Test embedding model
embedding_response = ollama.embed(
    model="nomic-embed-text",
    input="KK-ATLAS Enterprise AI is an enterprise AI platform."
)

print("\nEMBEDDING TEST:")
print("Vector dimensions:", len(embedding_response["embeddings"][0]))
print("Embedding successful!")
