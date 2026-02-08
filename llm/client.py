import os
import requests

HF_API_TOKEN = os.getenv("HF_API_TOKEN")

def call_llm(prompt: str, model: str):
    if not HF_API_TOKEN:
        raise RuntimeError("HF_API_TOKEN not set")

    headers = {
        "Authorization": f"Bearer {HF_API_TOKEN}",
        "Content-Type": "application/json",
    }

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 500,
            "temperature": 0.2,
            "return_full_text": False,
        },
    }

    response = requests.post(
        f"https://api-inference.huggingface.co/models/{model}",
        headers=headers,
        json=payload,
        timeout=90,
    )

    if response.status_code >= 400:
        raise RuntimeError(response.text)

    data = response.json()

    # HF inference returns a list
    return data[0]["generated_text"]
