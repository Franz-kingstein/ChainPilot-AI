import httpx
import os
from typing import Dict, List, Optional

class EtherscanService:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("ETHERSCAN_API_KEY")
        self.base_url = "https://api.etherscan.io/v2/api"

    async def get_wallet_transactions(self, address: str) -> List[Dict]:
        params = {
            "chainid": 1,
            "module": "account",
            "action": "txlist",
            "address": address,
            "startblock": 0,
            "endblock": 99999999,
            "page": 1,
            "offset": 10,
            "sort": "desc",
            "apikey": self.api_key
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(self.base_url, params=params)
                data = response.json()
                if data["status"] == "1":
                    return data["result"]
                else:
                    print(f"Etherscan Error: {data.get('message', 'Unknown Error')}")
                    return []
            except Exception as e:
                print(f"Error fetching transactions: {str(e)}")
                return []

    def summarize_transactions(self, transactions: List[Dict]) -> Dict:
        if not transactions:
            return {"inflow": 0, "outflow": 0, "count": 0, "insights": "No transactions found."}

        # Value is in Wei (10^18)
        total_inflow = 0
        total_outflow = 0
        
        # In a real app we'd check if 'to' is the wallet address for inflow, but we need the address
        # So we'll just handle basic parsing of values from the list
        for tx in transactions:
            val = int(tx.get("value", 0)) / (10**18)
            # This is a bit simplified without knowing which is inflow/outflow for the specific address
            # but for MVP this is the structure
            total_inflow += val
            
        return {
            "total_value_sum": round(total_inflow, 4),
            "count": len(transactions),
            "transactions": transactions[:5] # Top 5
        }
