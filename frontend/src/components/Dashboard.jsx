/**
 * Dashboard Stats Component
 */

function Dashboard({ stats, loading }) {
  const statCards = [
    {
      id: 'finance',
      icon: '💰',
      label: 'High-Risk Transactions',
      value: stats?.high_risk_transactions || 0,
      total: stats?.total_transactions || 0,
      change: '+12%',
      changeType: 'negative',
      className: 'finance'
    },
    {
      id: 'hr',
      icon: '👥',
      label: 'Burnout Risk Employees',
      value: stats?.burnout_risk_employees || 0,
      total: stats?.total_employees || 0,
      change: '-5%',
      changeType: 'positive',
      className: 'hr'
    },
    {
      id: 'partners',
      icon: '🤝',
      label: 'At-Risk Partners',
      value: stats?.churn_risk_partners || 0,
      total: stats?.total_partners || 0,
      change: '+8%',
      changeType: 'negative',
      className: 'partners'
    },
    {
      id: 'alerts',
      icon: '⚠️',
      label: 'Active Alerts',
      value: stats?.active_alerts || 0,
      total: null,  // No total for alerts - standalone count
      change: 'Now',
      changeType: 'neutral',
      className: 'alerts'
    }
  ]

  if (loading) {
    return (
      <div className="stats-grid">
        {[1, 2, 3, 4].map((i) => (
          <div key={i} className="stat-card" style={{ opacity: 0.5 }}>
            <div className="stat-card-header">
              <div className="stat-card-icon" style={{ background: 'var(--bg-secondary)' }}>
                <div className="loading-spinner"></div>
              </div>
            </div>
            <div className="stat-card-value">--</div>
            <div className="stat-card-label">Loading...</div>
          </div>
        ))}
      </div>
    )
  }

  return (
    <div className="stats-grid">
      {statCards.map((card) => (
        <div key={card.id} className={`stat-card ${card.className} fade-in`}>
          <div className="stat-card-header">
            <div className="stat-card-icon">{card.icon}</div>
            <span className={`stat-card-change ${card.changeType}`}>
              {card.change}
            </span>
          </div>
          <div className="stat-card-value">{card.value}</div>
          <div className="stat-card-label">
            {card.label}
            {card.total && (
              <span style={{ opacity: 0.6, marginLeft: '0.5rem' }}>
                / {card.total} total
              </span>
            )}
          </div>
        </div>
      ))}
    </div>
  )
}

export default Dashboard
