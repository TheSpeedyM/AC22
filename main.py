import requests
from config import HF_API_KEY

def classify_text(text):
    url = "https://huggingface.co/api-inference-models/text-classification"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    payload = {"inputs": text}

    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()  
    return response.json()

if __name__ == "__main__":
    sample_text ="THIS API HATES ME"
    result = classify_text(sample_text)
    print(result)