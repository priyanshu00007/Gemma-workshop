import requests

# This list holds the full conversation history
conversation = []

def chat(user_message):
    # Add the user's message to history
    conversation.append({
        "role": "user",
        "content": user_message
    })

    # Send the FULL history to Gemma
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "gemma3:latest",
            "messages": conversation,
            "stream": False
        }
    )
    reply = response.json()["message"]["content"]

    # Add Gemma's reply to history too
    conversation.append({
        "role": "assistant",
        "content": reply
    })
    return reply

# Interactive chat loop
print("Chat with Gemma 4! Type 'quit' to exit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    answer = chat(user_input)
    print(f"Gemma: {answer}")