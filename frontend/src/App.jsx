import { useState, useEffect } from 'react'
import Sidebar from './components/Sidebar'
import Dashboard from './components/Dashboard'
import QueryInterface from './components/QueryInterface'
import InsightsPanel from './components/InsightsPanel'

// API base URL - change this for production
const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function App() {
  const [dashboardStats, setDashboardStats] = useState(null)
  const [insights, setInsights] = useState([])
  const [activeTab, setActiveTab] = useState('dashboard')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Fetch dashboard data
  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true)
        
        // Fetch dashboard stats
        const statsRes = await fetch(`${API_BASE}/api/analytics/dashboard`)
        if (statsRes.ok) {
          const stats = await statsRes.json()
          setDashboardStats(stats)
        }

        // Fetch insights
        const insightsRes = await fetch(`${API_BASE}/api/insights/?limit=10`)
        if (insightsRes.ok) {
          const insightsData = await insightsRes.json()
          setInsights(insightsData)
        }

        setError(null)
      } catch (err) {
        console.error('Error fetching data:', err)
        setError('Unable to connect to backend. Please ensure the API is running.')
        // Set mock data for demo
        setDashboardStats({
          total_transactions: 500,
          high_risk_transactions: 42,
          total_employees: 150,
          burnout_risk_employees: 18,
          total_partners: 80,
          churn_risk_partners: 14,
          active_alerts: 74,
          insights_generated: 15
        })
      } finally {
        setLoading(false)
      }
    }

    fetchData()

    // Refresh every 30 seconds
    const interval = setInterval(fetchData, 30000)
    return () => clearInterval(interval)
  }, [])

  return (
    <div className="app">
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />
      
      <main className="main">
        <header className="header">
          <div className="header-left">
            <h2>Enterprise Intelligence Dashboard</h2>
            <p>Real-time cross-domain AI insights for Deriv</p>
          </div>
          <div className="header-right">
            <div className={`status-badge ${error ? 'warning' : 'healthy'}`}>
              <span className="status-dot"></span>
              {error ? 'Demo Mode' : 'Live'}
            </div>
          </div>
        </header>

        {error && (
          <div style={{
            background: 'rgba(245, 158, 11, 0.1)',
            border: '1px solid rgba(245, 158, 11, 0.3)',
            borderRadius: '0.75rem',
            padding: '1rem',
            marginBottom: '1.5rem',
            color: '#f59e0b',
            fontSize: '0.875rem'
          }}>
            ⚠️ {error} Running in demo mode with sample data.
          </div>
        )}

        <Dashboard stats={dashboardStats} loading={loading} />
        
        <div className="content-grid">
          <div className="card query-interface">
            <div className="card-header">
              <h3 className="card-title">🔍 AI Query Interface</h3>
            </div>
            <div className="card-body">
              <QueryInterface apiBase={API_BASE} />
            </div>
          </div>
          
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">⚡ Live Insights</h3>
              <span className="status-badge healthy">
                <span className="status-dot"></span>
                {insights.length} Active
              </span>
            </div>
            <div className="card-body">
              <InsightsPanel insights={insights} loading={loading} />
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

export default App
