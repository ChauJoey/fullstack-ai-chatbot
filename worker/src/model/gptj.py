import os
from dotenv import load_dotenv
import requests
import json

load_dotenv()

class GPT:
    def __init__(self):
        self.url = os.environ.get('MODEL_URL')
        self.headers = {
            "Authorization": f"Bearer {os.environ['HUGGINFACE_INFERENCE_TOKEN']}"
        }
        self.payload = {
            "messages": [
                {
                    "role": "user",
                    "content": ""
                }
            
            ],
            "model": "openai/gpt-oss-120b:scaleway"
        }
    
    def query(self, messages: list) -> str:
        payload = {
            "model": "openai/gpt-oss-120b:scaleway",
            "messages": messages,
        }
        response = requests.post(self.url, headers=self.headers, json=payload)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

if __name__ == "__main__":
    GPT().query("How are you")
    # print(response["choices"][0]["message"])
