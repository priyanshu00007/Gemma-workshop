import requests

def ask_gemma(question):
    """Send a question to Gemma 4 and return the answer."""
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma3:latest",
            "prompt": question,
            "stream": False  # wait for the full answer
        }
    )
    return response.json()["response"]

# Ask a question!
answer = ask_gemma("Explain what machine learning is in 2 simple sentences.")
print(answer)