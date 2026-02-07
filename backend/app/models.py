"""
Pydantic models for request/response schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class DomainType(str, Enum):
    FINANCE = "finance"
    HR = "hr"
    TRADING = "trading"
    PARTNERS = "partners"
    OPERATIONS = "operations"
    ALL = "all"


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


# Request Models
class QueryRequest(BaseModel):
    query: str = Field(..., description="Natural language query")
    domain: Optional[DomainType] = Field(default=DomainType.ALL, description="Domain to focus on")
    include_predictions: Optional[bool] = Field(default=True, description="Include predictive analytics")


class InsightFilters(BaseModel):
    domain: Optional[DomainType] = None
    risk_level: Optional[RiskLevel] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    limit: Optional[int] = Field(default=10, ge=1, le=100)


# Response Models
class Transaction(BaseModel):
    id: str
    timestamp: datetime
    amount: float
    currency: str
    type: str
    status: str
    risk_score: float
    description: str


class Employee(BaseModel):
    id: str
    name: str
    department: str
    role: str
    performance_score: float
    burnout_risk: float
    tenure_months: int


class Partner(BaseModel):
    id: str
    name: str
    type: str
    revenue_ytd: float
    churn_risk: float
    engagement_score: float
    last_activity: datetime


class Insight(BaseModel):
    id: str
    domain: DomainType
    title: str
    description: str
    severity: RiskLevel
    confidence: float
    timestamp: datetime
    affected_entities: List[str]
    recommendation: str
    data: Optional[Dict[str, Any]] = None


class Prediction(BaseModel):
    entity_id: str
    entity_type: str
    prediction_type: str
    probability: float
    confidence: float
    timeframe: str
    explanation: str


class QueryResponse(BaseModel):
    query: str
    response: str
    insights: List[Insight]
    predictions: List[Prediction]
    data_summary: Dict[str, Any]
    processing_time_ms: float
    sources: List[str]


class DashboardStats(BaseModel):
    total_transactions: int
    high_risk_transactions: int
    total_employees: int
    burnout_risk_employees: int
    total_partners: int
    churn_risk_partners: int
    active_alerts: int
    insights_generated: int


class DomainSummary(BaseModel):
    domain: DomainType
    status: str
    key_metrics: Dict[str, Any]
    top_insights: List[Insight]
    risk_level: RiskLevel
