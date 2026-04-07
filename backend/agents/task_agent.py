from services.firestore_service import FirestoreService
from google import genai
import os
import json
import re
from typing import List, Dict

class TaskAgent:
    def __init__(self, firestore_service: FirestoreService, api_key: str = None):
        self.firestore_service = firestore_service
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY is required.")
        self.client = genai.Client(api_key=self.api_key)

    def clean_json(self, text: str) -> str:
        text = re.sub(r'```json\s*|\s*```', '', text)
        return text.strip()

    async def execute(self, productivity_tasks: List[str]) -> List[Dict]:
        prompt = f"Refine these tasks: {json.dumps(productivity_tasks)}. Return ONLY a JSON list of objects with 'task' and 'priority' (High/Medium/Low)."
        response = self.client.models.generate_content(model='gemini-2.0-flash', contents=prompt)
        try:
            tasks_to_add = json.loads(self.clean_json(response.text))
            if isinstance(tasks_to_add, dict): tasks_to_add = [tasks_to_add]
            for t in tasks_to_add:
                await self.firestore_service.add_task(t.get("task", "New Task"))
            return tasks_to_add
        except:
            return [{"task": pt, "priority": "Medium"} for pt in productivity_tasks]
