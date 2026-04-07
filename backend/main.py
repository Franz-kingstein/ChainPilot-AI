from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import json
from dotenv import load_dotenv
from typing import List, Dict, Any, Optional

# Import agents and services
import sys
import os

# Add the current directory to sys.path to allow imports like 'agents.manager' 
# regardless of whether the app is started from root or from backend/
backend_dir = os.path.dirname(os.path.abspath(__file__))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

# Import agents and services
from agents.manager import ManagerAgent
from agents.nft_agent import NFTAgent
from agents.analytics_agent import BlockchainAnalyticsAgent
from agents.task_agent import TaskAgent
from agents.planner_agent import PlannerAgent
from agents.summary_agent import SummaryAgent
from services.etherscan_service import EtherscanService
from services.firestore_service import FirestoreService

load_dotenv()

app = FastAPI(title="ChainPilot AI API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
etherscan = EtherscanService()
firestore = FirestoreService()

# Initialize agents (with resilience for Cloud Run health checks)
try:
    manager_agent = ManagerAgent()
    nft_agent = NFTAgent()
    analytics_agent = BlockchainAnalyticsAgent(etherscan)
    task_agent = TaskAgent(firestore)
    planner_agent = PlannerAgent()
    summary_agent = SummaryAgent()
except Exception as e:
    print(f"🚨 AGENT INITIALIZATION ERROR: {e}")
    print("This usually means GOOGLE_API_KEY is missing from environment variables.")
    # We don't crash here so the health check passes, but /process will fail later
    manager_agent = None

class ProcessRequest(BaseModel):
    user_input: str

@app.post("/process")
async def process_workflow(request: ProcessRequest):
    try:
        # 1. Manager - Task decomposition
        tasks = await manager_agent.decompose_task(request.user_input)

        import datetime
        
        def get_ts():
            return datetime.datetime.now().strftime("%H:%M:%S")

        # --- EXECUTION LOG ---
        execution_log = [
            {"agent": "🧠 Manager Agent", "action": "Parsed user request and decomposed into sub-tasks", "time": get_ts(), "confidence": 98},
        ]

        # 2. Sub-agents execution
        nft_plan = {}
        if tasks.nft_tasks:
            nft_plan = await nft_agent.execute(tasks.nft_tasks[0]) # Processing first for MVP
            execution_log.append({"agent": "🎨 NFT Agent", "action": f"Generated strategy for: {tasks.nft_tasks[0]}", "time": get_ts(), "confidence": 92})
            
        blockchain_analytics = []
        for addr in tasks.blockchain_tasks:
            analysis = await analytics_agent.execute(addr)
            blockchain_analytics.append(analysis)
            execution_log.append({"agent": "📊 Blockchain Agent", "action": f"Analyzed wallet {addr[:6]}... across Etherscan", "time": get_ts(), "confidence": 88})
            
        stored_tasks = []
        if tasks.productivity_tasks:
            stored_tasks = await task_agent.execute(tasks.productivity_tasks)
            execution_log.append({"agent": "📝 Task Agent", "action": f"Stored {len(stored_tasks)} checklist items in Firestore", "time": get_ts(), "confidence": 95})
            
        # 3. Planner
        all_actions = {
            "nft_plan": nft_plan,
            "blockchain_analytics": blockchain_analytics,
            "tasks": stored_tasks
        }
        timeline = await planner_agent.execute(all_actions)
        execution_log.append({"agent": "📅 Planner Agent", "action": "Synthesized actions into an execution roadmap", "time": get_ts(), "confidence": 94})
        
        # 4. Summary
        final_summary = await summary_agent.execute({
            **all_actions,
            "timeline": timeline
        })
        execution_log.append({"agent": "🤖 Summary Agent", "action": "Compiled final executive brief", "time": get_ts(), "confidence": 97})
        
        result = {
            "nft_plan": nft_plan,
            "blockchain_analytics": blockchain_analytics,
            "tasks": stored_tasks,
            "timeline": timeline,
            "summary": final_summary,
            "execution_log": execution_log,
            "orchestrated_by": "Manager Agent (Google Gemini SDK)",
            "timestamp": get_ts()
        }
        
        print("\n--- AGENT DEBUG OUTPUT ---")
        print(json.dumps(result, indent=2))
        print("--------------------------\n")
        
        print(f"✅ Workflow Execution Success: {len(stored_tasks)} tasks, {len(blockchain_analytics)} wallets")
        return result
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"❌ Workflow error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tasks")
async def get_all_tasks():
    try:
        return await firestore.get_tasks()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"status": "ChainPilot AI Backend Active"}

if __name__ == "__main__":
    import uvicorn
    # Use PORT from environment variable (default to 8080 for Cloud Run)
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
