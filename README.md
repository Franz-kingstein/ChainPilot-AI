# ChainPilot AI – Multi-Agent Web3 Operations Coworker

ChainPilot AI is a multi-agent system designed to act as a digital coworker for Web3 operations. It leverages Google Gemini via the Generative AI Python SDK to perform task decomposition, NFT strategy generation, blockchain analytics, and automated task planning.

## 🎯 Features

- **Manager Agent**: Decomposes user intent into specialized agent tasks.
- **NFT Agent**: Generates launch strategies, smart contract steps, and marketing plans.
- **Blockchain Analytics Agent**: Integrates with Etherscan to analyze wallet address activity.
- **Task Agent**: Extracts and persists actionable tasks into Google Firestore.
- **Planner Agent**: Organizes all outputs into a chronological project timeline.
- **Summary Agent**: Provides a high-level executive report for the user.

## 🏗️ Architecture

- **Backend**: FastAPI
- **Database**: Google Cloud Firestore
- **AI Engine**: Google Gemini (1.5 Flash)
- **External API**: Etherscan API
- **Deployment**: Google Cloud Run (Dockerized)
- **Frontend**: React (Premium modern UI)

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.11+
- Node.js & npm
- Google Cloud Project with Firestore enabled
- API Keys: `GOOGLE_API_KEY`, `ETHERSCAN_API_KEY`

### 1. Environment Variables
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_gemini_api_key
ETHERSCAN_API_KEY=your_etherscan_api_key
GOOGLE_APPLICATION_CREDENTIALS=path_to_your_service_account_json (if running locally outside GCP)
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm start
```

## 🚀 Deployment to Cloud Run

1. Build the image:
```bash
docker build -t gcr.io/[PROJECT_ID]/chainpilot-backend ./backend
```
2. Push and Deploy:
```bash
docker push gcr.io/[PROJECT_ID]/chainpilot-backend
gcloud run deploy chainpilot-backend --image gcr.io/[PROJECT_ID]/chainpilot-backend --platform managed
```

## 📄 License
MIT
