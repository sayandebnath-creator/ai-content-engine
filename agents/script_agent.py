import requests
from prompts import SCRIPT_PROMPT

OLLAMA_URL = "http://localhost:11434/api/generate"


def generate_script(topic, niche):
    prompt = SCRIPT_PROMPT.format(
        topic=topic,
        niche=niche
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