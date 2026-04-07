from google import genai
import os
import json
import re
from typing import Dict

class NFTAgent:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY is required.")
        self.client = genai.Client(api_key=self.api_key)

    def clean_json(self, text: str) -> str:
        text = re.sub(r'```json\s*|\s*```', '', text)
        return text.strip()

    async def execute(self, task: str) -> Dict:
        prompt = f"Generate an NFT strategy for: {task}. Return ONLY JSON with smart_contract_steps (list of strings), metadata_structure (string), marketing_plan (list of strings)."
        response = self.client.models.generate_content(model='gemini-2.0-flash', contents=prompt)
        try:
            return json.loads(self.clean_json(response.text))
        except:
            return {"smart_contract_steps": ["Deploy ERC-721 contract", "Set up IPFS metadata", "Configure royalties"], "metadata_structure": "IPFS with traits and rarity", "marketing_plan": ["Twitter campaign", "Discord community", "Influencer partnerships"]}
