
import requests

print("Connecting to Ollama...")

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2",
        "prompt": "Explain AI agents in simple words.",
        "stream": False
    }
)

print(response.json()["response"])
