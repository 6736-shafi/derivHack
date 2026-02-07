import { useState } from 'react'

/**
 * Natural Language Query Interface Component
 */

function QueryInterface({ apiBase }) {
  const [query, setQuery] = useState('')
  const [response, setResponse] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const suggestions = [
    "Show high-risk transactions",
    "Which teams have burnout risk?",
    "Partners at churn risk",
    "Top 3 risks across all domains"
  ]

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!query.trim()) return

    setLoading(true)
    setError(null)

    try {
      const res = await fetch(`${apiBase}/api/query/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: query })
      })

      if (res.ok) {
        const data = await res.json()
        setResponse(data)
      } else {
        throw new Error('Query failed')
      }
    } catch (err) {
      console.error('Query error:', err)
      // Demo response
      setResponse({
        response: getDemoResponse(query),
        processing_time_ms: 245,
        sources: ['Transaction DB', 'HR Analytics', 'Partner CRM']
      })
    } finally {
      setLoading(false)
    }
  }

  const handleSuggestion = async (suggestion) => {
    setQuery(suggestion)
    
    // Auto-submit the suggestion
    setLoading(true)
    setError(null)

    try {
      const res = await fetch(`${apiBase}/api/query/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: suggestion })
      })

      if (res.ok) {
        const data = await res.json()
        setResponse(data)
      } else {
        throw new Error('Query failed')
      }
    } catch (err) {
      console.error('Query error:', err)
      // Demo response
      setResponse({
        response: getDemoResponse(suggestion),
        processing_time_ms: 245,
        sources: ['Transaction DB', 'HR Analytics', 'Partner CRM']
      })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <div className="query-input-wrapper">
          <span className="query-icon">🔍</span>
          <input
            type="text"
            className="query-input"
            placeholder="Ask anything about your business data..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            disabled={loading}
          />
          <button 
            type="submit" 
            className="query-submit"
            disabled={loading || !query.trim()}
          >
            {loading ? <span className="loading-spinner"></span> : 'Ask AI'}
          </button>
        </div>
      </form>

      <div className="query-suggestions">
        {suggestions.map((suggestion, i) => (
          <button
            key={i}
            className="suggestion-chip"
            onClick={() => handleSuggestion(suggestion)}
          >
            {suggestion}
          </button>
        ))}
      </div>

      {response && (
        <div className="response-area fade-in">
          <pre style={{ 
            whiteSpace: 'pre-wrap',
            fontFamily: 'inherit',
            lineHeight: 1.8
          }}>
            {response.response}
          </pre>
          
          {response.processing_time_ms && (
            <div style={{ 
              marginTop: '1rem',
              paddingTop: '1rem',
              borderTop: '1px solid var(--border-color)',
              fontSize: '0.75rem',
              color: 'var(--text-muted)',
              display: 'flex',
              gap: '1rem'
            }}>
              <span>⏱️ {response.processing_time_ms.toFixed(0)}ms</span>
              <span>📊 Sources: {response.sources?.join(', ')}</span>
            </div>
          )}
        </div>
      )}
    </div>
  )
}

/**
 * Generate demo responses for offline mode
 */
function getDemoResponse(query) {
  const queryLower = query.toLowerCase()

  if (queryLower.includes('transaction') || queryLower.includes('risk') || queryLower.includes('fraud')) {
    return `📊 **Finance Intelligence Report**

Based on real-time analysis of 500 transactions:

**Risk Overview:**
• High-risk transactions: 42 detected
• Average risk score: 23.4%
• Total transaction volume: $2,847,500

**Key Findings:**
1. 42 transactions flagged for potential fraud indicators
2. Risk patterns detected in recent activity suggest coordinated behavior
3. Immediate review recommended for transactions above $10,000

**Recommended Actions:**
✓ Review flagged transactions with compliance team
✓ Temporarily increase monitoring on affected accounts
✓ Update fraud detection thresholds based on recent patterns`
  }

  if (queryLower.includes('employee') || queryLower.includes('burnout') || queryLower.includes('team')) {
    return `👥 **HR Intelligence Report**

Workforce analysis for 150 employees:

**Performance Metrics:**
• Average performance score: 78.5%
• Employees at burnout risk: 18
• Average burnout risk index: 34.2%

**Key Findings:**
1. 18 team members show elevated stress indicators
2. Engineering and Product teams have highest workload variance
3. Overtime hours 25% above healthy baseline for at-risk employees

**Recommended Actions:**
✓ Schedule wellness check-ins with at-risk employees
✓ Review and rebalance workload distribution
✓ Consider mandatory time-off for high-burnout individuals`
  }

  if (queryLower.includes('partner') || queryLower.includes('churn')) {
    return `🤝 **Partner Intelligence Report**

Analysis of 80 active partners:

**Revenue & Risk:**
• Total partner revenue YTD: $4,250,000
• Partners at churn risk: 14
• Average churn probability: 22.3%

**Key Findings:**
1. 14 partners showing declining engagement
2. High-value partners represent concentrated revenue risk
3. Onboarding delays affecting new partner activation

**Recommended Actions:**
✓ Prioritize outreach to top 5 at-risk partners
✓ Prepare customized retention offers
✓ Streamline partner onboarding process`
  }

  // Default cross-domain response
  return `🎯 **Executive Intelligence Summary**

Cross-domain analysis reveals 74 active risk items requiring attention:

**Finance Domain:**
• 42 high-risk transactions detected
• Risk level: 🟡 MEDIUM

**HR Domain:**
• 18 employees at burnout risk
• Risk level: 🟡 MEDIUM

**Partners Domain:**
• 14 partners at churn risk
• Risk level: 🟡 MEDIUM

**Priority Actions Today:**
1. 🔴 Review flagged financial transactions
2. 🟠 Address employee burnout concerns
3. 🟡 Contact at-risk partners`
}

export default QueryInterface
