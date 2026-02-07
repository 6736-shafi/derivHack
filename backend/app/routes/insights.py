"""
Insights API endpoints - AI-generated insights and alerts
"""

from fastapi import APIRouter, Query
from typing import Optional, List
from datetime import datetime, timedelta
import random
import uuid

from app.models import (
    Insight,
    InsightFilters,
    DomainType,
    RiskLevel
)

router = APIRouter()


# Initialize AI Engine
from app.services.ai_engine import AIEngine
ai_engine = AIEngine()

def generate_insights() -> List[Insight]:
    """Generate insights using AI Engine based on real-time data"""
    # Load context data (same as AI engine uses)
    context = ai_engine._load_context_data()
    
    # Generate insights based on rules/data analysis from the engine
    insights = ai_engine._generate_relevant_insights(query="", context=context)
    
    # If no insights found (e.g. clean data), we could generate some based on context stats
    # or just return empty list
    return insights


@router.get("/", response_model=List[Insight])
async def get_insights(
    domain: Optional[DomainType] = Query(default=None),
    severity: Optional[RiskLevel] = Query(default=None),
    limit: int = Query(default=10, ge=1, le=50)
):
    """Get AI-generated insights with optional filtering"""
    insights = generate_insights()
    
    if domain and domain != DomainType.ALL:
        insights = [i for i in insights if i.domain == domain]
    
    if severity:
        insights = [i for i in insights if i.severity == severity]
    
    # Sort by severity and timestamp
    severity_order = {RiskLevel.CRITICAL: 0, RiskLevel.HIGH: 1, RiskLevel.MEDIUM: 2, RiskLevel.LOW: 3}
    insights.sort(key=lambda x: (severity_order.get(x.severity, 4), x.timestamp), reverse=False)
    
    return insights[:limit]


@router.get("/critical", response_model=List[Insight])
async def get_critical_insights():
    """Get only critical and high severity insights"""
    insights = generate_insights()
    critical = [i for i in insights if i.severity in [RiskLevel.CRITICAL, RiskLevel.HIGH]]
    return critical


@router.get("/summary")
async def get_insights_summary():
    """Get summary of insights by domain and severity"""
    insights = generate_insights()
    
    summary = {
        "total_insights": len(insights),
        "by_severity": {
            "critical": len([i for i in insights if i.severity == RiskLevel.CRITICAL]),
            "high": len([i for i in insights if i.severity == RiskLevel.HIGH]),
            "medium": len([i for i in insights if i.severity == RiskLevel.MEDIUM]),
            "low": len([i for i in insights if i.severity == RiskLevel.LOW]),
        },
        "by_domain": {
            "finance": len([i for i in insights if i.domain == DomainType.FINANCE]),
            "hr": len([i for i in insights if i.domain == DomainType.HR]),
            "partners": len([i for i in insights if i.domain == DomainType.PARTNERS]),
            "trading": len([i for i in insights if i.domain == DomainType.TRADING]),
            "operations": len([i for i in insights if i.domain == DomainType.OPERATIONS]),
        }
    }
    
    return summary
