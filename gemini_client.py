import os
import requests

from dotenv import load_dotenv
from modules.config import SYSTEM_INSTRUCTIONS

load_dotenv()


class GeminiClient:

    def __init__(self):

        self.api_key = os.getenv("GEMINI_API_KEY")

        if not self.api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing in the .env file."
            )

        self.model = "gemini-3.5-flash-lite"

        self.url = (
            f"https://generativelanguage.googleapis.com/v1beta/"
            f"models/{self.model}:generateContent"
        )

    def generate_response(self, history):

        headers = {
            "Content-Type": "application/json"
        }

        params = {
            "key": self.api_key
        }

        payload = {
            "systemInstruction": {
                "parts": [
                    {"text": SYSTEM_INSTRUCTIONS}
                ]
            },
            "contents": history,
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 2048
            }
        }

        response = requests.post(
            self.url,
            headers=headers,
            params=params,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

        result = response.json()

        return result["candidates"][0]["content"]["parts"][0]["text"]