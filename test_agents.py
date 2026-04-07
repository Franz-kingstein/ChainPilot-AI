import asyncio
import os
import json
from dotenv import load_dotenv

# Set up path to import agents
import sys
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from agents.manager import ManagerAgent
from agents.nft_agent import NFTAgent
from agents.analytics_agent import BlockchainAnalyticsAgent
from agents.task_agent import TaskAgent
from agents.planner_agent import PlannerAgent
from agents.summary_agent import SummaryAgent
from services.etherscan_service import EtherscanService
from services.firestore_service import FirestoreService

async def main():
    load_dotenv()
    print("🚀 ChainPilot AI - Multi-Agent Simulation Starting...")
    
    # 1. Initialize Services
    etherscan = EtherscanService()
    # Note: Firestore might fail locally without credentials, so we'll mock it if needed
    firestore = FirestoreService()
    
    # 2. Initialize Agents
    manager = ManagerAgent()
    nft = NFTAgent()
    analytics = BlockchainAnalyticsAgent(etherscan)
    task_a = TaskAgent(firestore)
    planner = PlannerAgent()
    summary = SummaryAgent()
    
    user_input = "I want to launch a 3D avatar NFT collection and check the wallet 0x71C7656EC7ab88b098defB751B7401B5f6d8976F. Also remind me to post on Twitter."
    print(f"\nUser Input: {user_input}")
    
    # Execution Workflow
    print("\n[1/5] Manager Agent: Decomposing task...")
    tasks = await manager.decompose_task(user_input)
    print(f"Tasks: {tasks}")
    
    print("\n[2/5] Sub-Agents: Executing NFT & Analytics...")
    nft_plan = await nft.execute(tasks.nft_tasks[0]) if tasks.nft_tasks else {}
    
    blockchain_results = []
    for addr in tasks.blockchain_tasks:
        res = await analytics.execute(addr)
        blockchain_results.append(res)
    
    # Productivity tasks (Try-except for firestore creds)
    stored_tasks = []
    try:
        stored_tasks = await task_a.execute(tasks.productivity_tasks)
    except Exception as e:
        print(f"   (Firestore Note: {e})")
        stored_tasks = [{"task": t, "status": "pending"} for t in tasks.productivity_tasks]

    print("\n[3/5] Planner Agent: Generating timeline...")
    all_actions = {
        "nft_plan": nft_plan,
        "blockchain_analytics": blockchain_results,
        "tasks": stored_tasks
    }
    timeline = await planner.execute(all_actions)
    
    print("\n[4/5] Summary Agent: Consolidating results...")
    final_report = await summary.execute({**all_actions, "timeline": timeline})
    
    print("\n" + "="*50)
    print("🏆 FINAL OUTPUT (ChainPilot AI API Response)")
    print("="*50)
    print(json.dumps({
        "summary": final_report,
        "nft_plan": nft_plan,
        "blockchain_analytics": blockchain_results,
        "tasks": stored_tasks,
        "timeline": timeline
    }, indent=2))
    print("="*50)

if __name__ == "__main__":
    asyncio.run(main())
