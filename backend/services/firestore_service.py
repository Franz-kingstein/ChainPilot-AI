import os
from google.cloud import firestore
from datetime import datetime
import uuid

class FirestoreService:
    def __init__(self):
        try:
            # Specifying the 'blockchain' database as seen in the user's console
            self.db = firestore.Client(database="blockchain")
            self.collection = self.db.collection('tasks')
            self.mock = False
        except Exception as e:
            print(f"⚠️  Firestore Warning: Credentials not found. Running in simulation mode. ({e})")
            self.mock = True

    async def add_task(self, task_content: str, status: str = "pending"):
        if self.mock:
            return f"mock-{str(uuid.uuid4())[:8]}"
        task_id = str(uuid.uuid4())
        task_id = str(uuid.uuid4())
        task_data = {
            "id": task_id,
            "task": task_content,
            "status": status,
            "created_at": datetime.now() # Firestore will handle this if we use firestore.SERVER_TIMESTAMP
        }
        self.collection.document(task_id).set(task_data)
        return task_id

    async def get_tasks(self):
        if self.mock:
            return [{"task": "Sample Task (Mock)", "status": "demo"}]
        docs = self.collection.stream()
        tasks = []
        for doc in docs:
            task = doc.to_dict()
            # Convert datetime to string for JSON serialization
            if "created_at" in task and task["created_at"]:
                task["created_at"] = task["created_at"].isoformat()
            tasks.append(task)
        return tasks
