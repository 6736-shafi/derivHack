"""
Analytics API endpoints - Dashboard stats and domain metrics
"""

from fastapi import APIRouter, Query
from typing import Optional
import pandas as pd
import os

from app.models import (
    DashboardStats,
    DomainSummary,
    DomainType,
    RiskLevel,
    Insight
)

router = APIRouter()

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")


def load_data():
    """Load all synthetic data files"""
    try:
        transactions = pd.read_csv(os.path.join(DATA_DIR, "transactions.csv"))
        employees = pd.read_csv(os.path.join(DATA_DIR, "employees.csv"))
        partners = pd.read_csv(os.path.join(DATA_DIR, "partners.csv"))
        return transactions, employees, partners
    except Exception as e:
        print(f"Error loading data: {e}")
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()


@router.get("/dashboard", response_model=DashboardStats)
async def get_dashboard_stats():
    """Get overall dashboard statistics"""
    transactions, employees, partners = load_data()
    
    # Calculate stats
    high_risk_txns = len(transactions[transactions.get("risk_score", pd.Series([0])) > 0.7]) if not transactions.empty else 0
    burnout_employees = len(employees[employees.get("burnout_risk", pd.Series([0])) > 0.6]) if not employees.empty else 0
    churn_partners = len(partners[partners.get("churn_risk", pd.Series([0])) > 0.5]) if not partners.empty else 0
    
    return DashboardStats(
        total_transactions=len(transactions),
        high_risk_transactions=high_risk_txns,
        total_employees=len(employees),
        burnout_risk_employees=burnout_employees,
        total_partners=len(partners),
        churn_risk_partners=churn_partners,
        active_alerts=high_risk_txns + burnout_employees + churn_partners,
        insights_generated=15  # Placeholder
    )


@router.get("/domain/{domain}", response_model=DomainSummary)
async def get_domain_summary(domain: DomainType):
    """Get summary for a specific domain"""
    transactions, employees, partners = load_data()
    
    if domain == DomainType.FINANCE:
        risk_score = transactions["risk_score"].mean() if not transactions.empty and "risk_score" in transactions.columns else 0.3
        metrics = {
            "total_volume": float(transactions["amount"].sum()) if not transactions.empty and "amount" in transactions.columns else 0,
            "transaction_count": len(transactions),
            "avg_risk_score": float(risk_score),
            "high_risk_count": len(transactions[transactions["risk_score"] > 0.7]) if not transactions.empty and "risk_score" in transactions.columns else 0
        }
        risk = RiskLevel.HIGH if risk_score > 0.6 else RiskLevel.MEDIUM if risk_score > 0.4 else RiskLevel.LOW
        
    elif domain == DomainType.HR:
        burnout_avg = employees["burnout_risk"].mean() if not employees.empty and "burnout_risk" in employees.columns else 0.3
        metrics = {
            "total_employees": len(employees),
            "avg_performance": float(employees["performance_score"].mean()) if not employees.empty and "performance_score" in employees.columns else 0,
            "avg_burnout_risk": float(burnout_avg),
            "at_risk_count": len(employees[employees["burnout_risk"] > 0.6]) if not employees.empty and "burnout_risk" in employees.columns else 0
        }
        risk = RiskLevel.HIGH if burnout_avg > 0.6 else RiskLevel.MEDIUM if burnout_avg > 0.4 else RiskLevel.LOW
        
    elif domain == DomainType.PARTNERS:
        churn_avg = partners["churn_risk"].mean() if not partners.empty and "churn_risk" in partners.columns else 0.3
        metrics = {
            "total_partners": len(partners),
            "total_revenue": float(partners["revenue_ytd"].sum()) if not partners.empty and "revenue_ytd" in partners.columns else 0,
            "avg_churn_risk": float(churn_avg),
            "at_risk_count": len(partners[partners["churn_risk"] > 0.5]) if not partners.empty and "churn_risk" in partners.columns else 0
        }
        risk = RiskLevel.HIGH if churn_avg > 0.5 else RiskLevel.MEDIUM if churn_avg > 0.35 else RiskLevel.LOW
        
    else:
        metrics = {"message": "Domain-specific metrics not available"}
        risk = RiskLevel.LOW
    
    return DomainSummary(
        domain=domain,
        status="operational",
        key_metrics=metrics,
        top_insights=[],  # Will be populated by insights endpoint
        risk_level=risk
    )


@router.get("/transactions")
async def get_transactions(
    limit: int = Query(default=50, ge=1, le=500),
    risk_threshold: Optional[float] = Query(default=None, ge=0, le=1)
):
    """Get transaction data with optional risk filtering"""
    transactions, _, _ = load_data()
    
    if transactions.empty:
        return {"transactions": [], "total": 0}
    
    if risk_threshold:
        transactions = transactions[transactions["risk_score"] >= risk_threshold]
    
    # Sort by risk score descending
    if "risk_score" in transactions.columns:
        transactions = transactions.sort_values("risk_score", ascending=False)
    
    return {
        "transactions": transactions.head(limit).to_dict(orient="records"),
        "total": len(transactions)
    }


@router.get("/employees")
async def get_employees(
    limit: int = Query(default=50, ge=1, le=500),
    burnout_threshold: Optional[float] = Query(default=None, ge=0, le=1)
):
    """Get employee data with optional burnout risk filtering"""
    _, employees, _ = load_data()
    
    if employees.empty:
        return {"employees": [], "total": 0}
    
    if burnout_threshold:
        employees = employees[employees["burnout_risk"] >= burnout_threshold]
    
    # Sort by burnout risk descending
    if "burnout_risk" in employees.columns:
        employees = employees.sort_values("burnout_risk", ascending=False)
    
    return {
        "employees": employees.head(limit).to_dict(orient="records"),
        "total": len(employees)
    }


@router.get("/partners")
async def get_partners(
    limit: int = Query(default=50, ge=1, le=500),
    churn_threshold: Optional[float] = Query(default=None, ge=0, le=1)
):
    """Get partner data with optional churn risk filtering"""
    _, _, partners = load_data()
    
    if partners.empty:
        return {"partners": [], "total": 0}
    
    if churn_threshold:
        partners = partners[partners["churn_risk"] >= churn_threshold]
    
    # Sort by churn risk descending
    if "churn_risk" in partners.columns:
        partners = partners.sort_values("churn_risk", ascending=False)
    
    return {
        "partners": partners.head(limit).to_dict(orient="records"),
        "total": len(partners)
    }
