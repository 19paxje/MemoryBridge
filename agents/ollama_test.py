import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": "Say hello to MemoryBridge in one short sentence.",
        "stream": False
    }
)

print(response.json()["response"])