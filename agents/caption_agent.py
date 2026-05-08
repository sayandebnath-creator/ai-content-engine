import requests
from prompts import CAPTION_PROMPT

OLLAMA_URL = "http://localhost:11434/api/generate"


def generate_caption(script):
    prompt = CAPTION_PROMPT.format(
        script=script
    )

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()

    return data["response"]