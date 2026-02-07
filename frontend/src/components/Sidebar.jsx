/**
 * Sidebar Navigation Component
 */

function Sidebar({ activeTab, setActiveTab }) {
  const navItems = [
    { id: 'dashboard', icon: '📊', label: 'Dashboard' },
    { id: 'finance', icon: '💰', label: 'Finance' },
    { id: 'hr', icon: '👥', label: 'HR & Talent' },
    { id: 'partners', icon: '🤝', label: 'Partners' },
    { id: 'trading', icon: '📈', label: 'Trading' },
    { id: 'operations', icon: '⚙️', label: 'Operations' },
  ]

  return (
    <aside className="sidebar">
      <div className="logo">
        <div className="logo-icon">D</div>
        <h1>Deriv AI</h1>
      </div>

      <nav className="nav">
        <div className="nav-section">
          <div className="nav-section-title">Navigation</div>
          {navItems.map((item) => (
            <div
              key={item.id}
              className={`nav-item ${activeTab === item.id ? 'active' : ''}`}
              onClick={() => setActiveTab(item.id)}
            >
              <span className="nav-item-icon">{item.icon}</span>
              <span className="nav-item-text">{item.label}</span>
            </div>
          ))}
        </div>

        <div className="nav-section">
          <div className="nav-section-title">Actions</div>
          <div className="nav-item">
            <span className="nav-item-icon">📝</span>
            <span className="nav-item-text">Reports</span>
          </div>
          <div className="nav-item">
            <span className="nav-item-icon">⚡</span>
            <span className="nav-item-text">Alerts</span>
          </div>
          <div className="nav-item">
            <span className="nav-item-icon">⚙️</span>
            <span className="nav-item-text">Settings</span>
          </div>
        </div>
      </nav>

      <div style={{ 
        marginTop: 'auto', 
        padding: '1rem',
        background: 'rgba(99, 102, 241, 0.1)',
        borderRadius: '0.75rem',
        fontSize: '0.75rem',
        color: 'var(--text-secondary)'
      }}>
        <div style={{ fontWeight: '600', marginBottom: '0.25rem', color: 'var(--accent-primary)' }}>
          🚀 Deriv AI Hackathon
        </div>
        Enterprise Intelligence Agent v1.0
      </div>
    </aside>
  )
}

export default Sidebar
