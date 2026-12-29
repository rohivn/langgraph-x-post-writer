import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

from config import LLM_MODEL


class OpenRouterLLM:
    def __init__(self, model: str = LLM_MODEL):
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv("OPENROUTER_API_KEY"),
        )
        self.model = model.strip()

    def invoke(self, prompt: str, system: str = "") -> str:
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.85,
        )
        return response.choices[0].message.content


llm = OpenRouterLLM()