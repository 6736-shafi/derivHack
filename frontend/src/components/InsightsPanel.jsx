/**
 * Insights Panel Component - Shows live AI-generated insights
 */

function InsightsPanel({ insights, loading }) {
  // Demo insights if none from API
  const displayInsights = insights.length > 0 ? insights : [
    {
      id: '1',
      domain: 'finance',
      title: 'Unusual Transaction Pattern Detected',
      description: 'Multiple high-value transactions from similar IP ranges in the last 2 hours.',
      severity: 'high',
      timestamp: new Date().toISOString()
    },
    {
      id: '2',
      domain: 'hr',
      title: 'Engineering Team Burnout Risk',
      description: '5 team members show elevated burnout indicators with increased overtime.',
      severity: 'high',
      timestamp: new Date().toISOString()
    },
    {
      id: '3',
      domain: 'partners',
      title: 'High-Value Partner Churn Risk',
      description: 'Top 10% revenue partner showing declining engagement metrics.',
      severity: 'critical',
      timestamp: new Date().toISOString()
    },
    {
      id: '4',
      domain: 'trading',
      title: 'Market Volatility Alert',
      description: 'Current market volatility 35% above average, increased margin call risk.',
      severity: 'medium',
      timestamp: new Date().toISOString()
    },
    {
      id: '5',
      domain: 'operations',
      title: 'API Performance Degradation',
      description: 'Response times increased 40% in the last hour.',
      severity: 'high',
      timestamp: new Date().toISOString()
    }
  ]

  const severityIcons = {
    critical: '🔴',
    high: '🟠',
    medium: '🟡',
    low: '🟢'
  }

  if (loading) {
    return (
      <div className="insights-list">
        {[1, 2, 3].map((i) => (
          <div key={i} className="insight-item medium" style={{ opacity: 0.5 }}>
            <div className="insight-icon">
              <div className="loading-spinner"></div>
            </div>
            <div className="insight-content">
              <div className="insight-title">Loading...</div>
              <div className="insight-description">Fetching latest insights</div>
            </div>
          </div>
        ))}
      </div>
    )
  }

  return (
    <div className="insights-list">
      {displayInsights.slice(0, 5).map((insight) => (
        <div 
          key={insight.id} 
          className={`insight-item ${insight.severity?.toLowerCase() || 'medium'} fade-in`}
        >
          <div className="insight-icon">
            {severityIcons[insight.severity?.toLowerCase()] || '🟡'}
          </div>
          <div className="insight-content">
            <div className="insight-title">{insight.title}</div>
            <div className="insight-description">{insight.description}</div>
            <div className="insight-meta">
              <span className={`insight-badge ${insight.domain?.toLowerCase() || 'other'}`}>
                {insight.domain || 'System'}
              </span>
              <span>{formatTime(insight.timestamp)}</span>
            </div>
          </div>
        </div>
      ))}
      
      {displayInsights.length > 5 && (
        <button className="btn btn-secondary" style={{ width: '100%', justifyContent: 'center', marginTop: '0.5rem' }}>
          View All {displayInsights.length} Insights
        </button>
      )}
    </div>
  )
}

/**
 * Format timestamp to relative time
 */
function formatTime(timestamp) {
  if (!timestamp) return 'Just now'
  
  const now = new Date()
  const time = new Date(timestamp)
  const diff = Math.floor((now - time) / 1000 / 60) // in minutes

  if (diff < 1) return 'Just now'
  if (diff < 60) return `${diff}m ago`
  if (diff < 1440) return `${Math.floor(diff / 60)}h ago`
  return `${Math.floor(diff / 1440)}d ago`
}

export default InsightsPanel
