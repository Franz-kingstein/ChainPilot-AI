from google import genai
import os
import json
import re
from typing import Dict, List
from pydantic import BaseModel

class TaskList(BaseModel):
    nft_tasks: List[str] = []
    blockchain_tasks: List[str] = []
    productivity_tasks: List[str] = []

class ManagerAgent:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY is required.")
        self.client = genai.Client(api_key=self.api_key)

    def clean_json(self, text: str) -> str:
        text = re.sub(r'```json\s*|\s*```', '', text)
        return text.strip()

    async def decompose_task(self, user_input: str) -> TaskList:
        prompt = f"""
        Analyze: "{user_input}"
        Return ONLY a JSON object with these keys:
        - nft_tasks: list of NFT/blockchain project tasks
        - blockchain_tasks: list of wallet addresses to analyze
        - productivity_tasks: list of reminders/todo items
        If none found, provide a reasonable default. Example:
        {{"nft_tasks": ["Research NFT strategy"], "blockchain_tasks": [], "productivity_tasks": ["Setup project"]}}
        """
        response = self.client.models.generate_content(
            model='gemini-2.0-flash',
            contents=prompt
        )
        try:
            return TaskList(**json.loads(self.clean_json(response.text)))
        except Exception as e:
            print(f"Manager Error: {e} | Raw: {response.text[:100]}")
            return TaskList(
                nft_tasks=["General NFT Strategy Research"],
                blockchain_tasks=[],
                productivity_tasks=["Initial project setup"]
            )
