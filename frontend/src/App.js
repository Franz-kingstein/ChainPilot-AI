import React, { useState, useEffect } from 'react';
import './index.css';

const API_URL = "https://chainpilot-api-948701549227.us-central1.run.app";

function App() {
  const [userInput, setUserInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [tasks, setTasks] = useState([]);
  const [loadingMessage, setLoadingMessage] = useState('');

  const loadingSteps = [
    "🧠 Manager Agent: Parsing user intent...",
    "🎨 NFT Agent: Drafting smart contract architecture...",
    "📊 Blockchain Agent: Auditing Etherscan transaction history...",
    "📝 Task Agent: Synchronizing items with Firestore...",
    "📅 Planner Agent: Optimizing project timeline...",
    "🤖 Summary Agent: Finalizing executive brief..."
  ];

  useEffect(() => {
    fetchTasks();
  }, []);

  useEffect(() => {
    let interval;
    if (loading) {
      let step = 0;
      setLoadingMessage(loadingSteps[0]);
      interval = setInterval(() => {
        step = (step + 1) % loadingSteps.length;
        setLoadingMessage(loadingSteps[step]);
      }, 2500);
    }
    return () => clearInterval(interval);
  }, [loading]);

  const fetchTasks = async () => {
    try {
      const response = await fetch(`${API_URL}/tasks`);
      const data = await response.json();
      if (Array.isArray(data)) {
        setTasks(data);
      } else {
        setTasks([]);
      }
    } catch (error) {
      console.error('Error fetching tasks:', error);
    }
  };

  const handleProcess = async (e) => {
    e.preventDefault();
    if (!userInput) return;

    setLoading(true);
    setResult(null);

    try {
      const response = await fetch(`${API_URL}/process`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_input: userInput }),
      });
      const data = await response.json();
      setResult(data);
      fetchTasks();
    } catch (error) {
      console.error('Error processing:', error);
      alert('Failed to process. Make sure backend is running.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <header>
        <div className="logo">CHAINPILOT AI</div>
        <div className="nav">
          <span style={{ color: 'var(--accent-web3)', fontWeight: 600 }}>⚡ Decentralized Multi-Agent Taskforce</span>
        </div>
      </header>

      <div className="hero">
        <h1>Your Web3 Coworker</h1>
        <p>Orchestrating autonomous agents for NFT strategy, blockchain analytics, and team productivity.</p>
      </div>

      <section className="input-section">
        <form onSubmit={handleProcess} className="input-group">
          <input
            type="text"
            placeholder="e.g., I want to launch a genesis NFT and check wallet 0x742d35Cc6634C0532925a3b844Bc454e4438f44e..."
            value={userInput}
            onChange={(e) => setUserInput(e.target.value)}
          />
          <button type="submit" disabled={loading}>
            {loading ? 'Executing Agents...' : 'Run Operations'}
          </button>
        </form>

        {loading && (
          <div style={{ marginTop: '2rem' }}>
            <div className="loading-agent">
              <span className="pulse"></span>
              {loadingMessage}
            </div>
            <div className="loading-spinner" style={{ margin: '1rem auto' }}></div>
          </div>
        )}
      </section>

      {result && (
        <>
          {/* Orchestration Header */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem', padding: '0 0.5rem' }}>
            <span style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', fontWeight: 500 }}>
              🧠 Orchestrated by {result.orchestrated_by}
            </span>
            <span style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>
              Execution Time: {result.timestamp}
            </span>
          </div>

          {/* Agent Execution Log */}
          <div className="card" style={{ marginBottom: '2rem', border: '1px solid rgba(99, 102, 241, 0.3)' }}>
            <h3 style={{ fontSize: '1rem', color: 'var(--text-secondary)' }}>⚙️ Real-time Agent Activity Feed</h3>
            <div className="log-container">
              {result.execution_log?.map((log, i) => (
                <div key={i} className="log-entry" style={{ justifyContent: 'space-between' }}>
                  <div style={{ display: 'flex', gap: '15px' }}>
                    <span style={{ color: 'var(--text-secondary)', opacity: 0.6 }}>[{log.time}]</span>
                    <span style={{ fontWeight: 600, minWidth: '140px', color: 'var(--accent-web3)' }}>{log.agent}</span>
                    <span style={{ color: 'var(--text-secondary)' }}>➔ {log.action}</span>
                  </div>
                  <div className="task-badge" style={{ margin: 0, fontSize: '0.7rem', background: 'rgba(34, 211, 238, 0.05)' }}>
                    Confidence: {log.confidence}%
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="results-grid">
            {/* Executive Summary */}
            <div className="card summary-card">
              <h3>🏁 Mission Brief</h3>
              <div className="card-content">
                <p style={{ fontSize: '1.2rem', marginBottom: '1rem', color: 'white' }}>{result.summary?.executive_summary}</p>
                <div style={{ display: 'flex', gap: '0.8rem', flexWrap: 'wrap' }}>
                  {result.summary?.key_takeaways?.map((takeaway, i) => (
                    <div key={i} className="task-badge" style={{ background: 'rgba(99, 102, 241, 0.2)', color: 'white' }}>
                      ✨ {takeaway}
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* NFT Strategy */}
            <div className="card">
              <h3>🎨 NFT Launch Strategy</h3>
              <div className="card-content">
                <h4>Smart Contract</h4>
                <ul style={{ listStyle: 'none', marginBottom: '1.5rem', marginTop: '0.5rem' }}>
                  {result.nft_plan?.smart_contract_steps?.map((step, i) => <li key={i}>✅ {step}</li>)}
                </ul>
                <h4>Metadata Structure</h4>
                <p style={{ marginBottom: '1.5rem' }}>{result.nft_plan?.metadata_structure}</p>
                <h4>Marketing Roadmap</h4>
                <ul style={{ listStyle: 'none' }}>
                  {result.nft_plan?.marketing_plan?.map((step, i) => <li key={i}>🚀 {step}</li>)}
                </ul>
              </div>
            </div>

            {/* Blockchain Analytics */}
            <div className="card">
              <h3>📊 Wallet Analytics (Etherscan Verified)</h3>
              <div className="card-content">
                {result.blockchain_analytics?.map((analytics, i) => (
                  <div key={i} style={{ marginBottom: '1.5rem', border: '1px solid var(--glass-border)', padding: '1rem', borderRadius: '15px', background: 'rgba(0,0,0,0.2)' }}>
                    <p><strong>Wallet:</strong> <code style={{ color: 'var(--accent-web3)' }}>{analytics.address}</code></p>
                    <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '0.8rem' }}>
                      <span><strong>Balance:</strong> {analytics.total_in_eth} ETH</span>
                      <span><strong>Tx Count:</strong> {analytics.tx_count}</span>
                    </div>
                    <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '0.4rem' }}>
                      <span><strong>Risk Score:</strong> {analytics.risk_score}/10</span>
                      <span className="task-badge">{analytics.activity_level} Activity</span>
                    </div>
                    <p style={{ marginTop: '1rem', color: 'white' }}>{analytics.insights}</p>
                  </div>
                ))}
                {(!result.blockchain_analytics || result.blockchain_analytics.length === 0) && <p>No blockchain addresses detected to audit.</p>}
              </div>
            </div>

            {/* Project Timeline */}
            <div className="card">
              <h3>📅 Execution Timeline</h3>
              <div className="card-content">
                {result.timeline?.map((item, i) => (
                  <div key={i} className="timeline-item">
                    <div className="timeline-time">{item.timeframe}</div>
                    <p>{item.goal}</p>
                  </div>
                ))}
              </div>
            </div>

            {/* Tasks persistence */}
            <div className="card">
              <h3>📝 Action Items (Stored in Firestore)</h3>
              <div className="card-content">
                {result.tasks?.map((task, i) => (
                  <div key={i} style={{ marginBottom: '0.8rem', padding: '0.8rem', border: '1px solid var(--glass-border)', borderRadius: '10px', display: 'flex', alignItems: 'center', gap: '10px' }}>
                    <div className="task-badge" style={{ margin: 0 }}>{task.priority}</div>
                    <span style={{ color: 'white' }}>{task.task}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </>
      )}

      {/* Task history from database */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '5rem', marginBottom: '2rem' }}>
        <h2>🗄️ Firestore Task Registry</h2>
        <button onClick={fetchTasks} style={{ padding: '0.6rem 1.2rem', fontSize: '0.9rem' }}>Refresh Database</button>
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1.5rem', marginBottom: '5rem' }}>
        {Array.isArray(tasks) && tasks.map((task, i) => (
          <div key={i} className="card" style={{ padding: '1.2rem', position: 'relative' }}>
            <div style={{ position: 'absolute', top: '1rem', right: '1rem', opacity: 0.3 }}>
              <span style={{ fontSize: '2rem' }}>📄</span>
            </div>
            <p style={{ fontSize: '1rem', color: 'white', marginBottom: '1rem', paddingRight: '2rem' }}>{task.task}</p>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.8rem', borderTop: '1px solid var(--glass-border)', paddingTop: '1rem' }}>
              <span className="task-badge" style={{ background: 'rgba(168, 85, 247, 0.1)', color: 'var(--accent-secondary)' }}>{task.status}</span>
              <span style={{ color: 'var(--text-secondary)' }}>
                {task.created_at ? new Date(task.created_at).toLocaleString() : 'Just now'}
              </span>
            </div>
          </div>
        ))}
        {(!Array.isArray(tasks) || tasks.length === 0) && <p>Database is empty. Execute a command to store tasks.</p>}
      </div>
    </div>
  );
}

export default App;
