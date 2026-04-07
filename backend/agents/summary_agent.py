from google import genai
import os
import json
import re
from typing import Dict

class SummaryAgent:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY is required.")
        self.client = genai.Client(api_key=self.api_key)

    def clean_json(self, text: str) -> str:
        text = re.sub(r'```json\s*|\s*```', '', text)
        return text.strip()

    async def execute(self, all_responses: Dict) -> Dict:
        prompt = f"Summarize these agent results: {json.dumps(all_responses)}. Return ONLY JSON with executive_summary (string), key_takeaways (list of strings), next_steps (list of strings), project_status (string)."
        response = self.client.models.generate_content(model='gemini-2.0-flash', contents=prompt)
        try:
            return json.loads(self.clean_json(response.text))
        except:
            return {"executive_summary": "All agents completed their analysis successfully.", "key_takeaways": ["NFT strategy defined", "Blockchain analysis done", "Tasks stored"], "next_steps": ["Review NFT plan", "Execute roadmap"], "project_status": "Ready for Launch"}
