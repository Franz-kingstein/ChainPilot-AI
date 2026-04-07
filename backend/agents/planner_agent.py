from google import genai
import os
import json
import re
from typing import Dict, List

class PlannerAgent:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY is required.")
        self.client = genai.Client(api_key=self.api_key)

    def clean_json(self, text: str) -> str:
        text = re.sub(r'```json\s*|\s*```', '', text)
        return text.strip()

    async def execute(self, all_actions: Dict) -> List[Dict]:
        prompt = f"Create a project timeline for: {json.dumps(all_actions)}. Return ONLY a JSON list of objects with timeframe and goal."
        response = self.client.models.generate_content(model='gemini-2.0-flash', contents=prompt)
        try:
            return json.loads(self.clean_json(response.text))
        except:
            return [{"timeframe": "Week 1", "goal": "Initial research and setup"}, {"timeframe": "Week 2-3", "goal": "Development and testing"}, {"timeframe": "Month 2", "goal": "Launch and marketing"}]
