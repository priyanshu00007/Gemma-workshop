import requests
import base64

def analyze_image(image_path, question):
    """Ask Gemma a question about an image."""

    # Read the image and convert to base64
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma3:latest",
            "prompt": question,
            "images": [image_data],  # pass the image here
            "stream": False
        }
    )
    return response.json()["response"]

# Try it — change the path and question!
result = analyze_image(
    "image.png",
    "What is in this image? Describe it in detail."
)
print(result)