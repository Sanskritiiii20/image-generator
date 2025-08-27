import requests

# Your Hugging Face API token
API_TOKEN = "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"

# Model endpoint
API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2"

# Your prompt
prompt = "a futuristic city at sunset"

# Send the request
response = requests.post(
    API_URL,
    headers={"Authorization": f"Bearer {API_TOKEN}"},
    json={"inputs": prompt}
)

# Save the image
if response.status_code == 200:
    with open("generated_image.png", "wb") as f:
        f.write(response.content)
    print("✅ Image saved as generated_image.png")
else:
    print("❌ Error:", response.status_code)
    print(response.text)
