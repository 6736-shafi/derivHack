"""
Query API endpoints - Natural language query interface
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
import time
import os

from app.models import (
    QueryRequest,
    QueryResponse,
    Insight,
    Prediction,
    DomainType,
    RiskLevel
)
from app.services.ai_engine import AIEngine

router = APIRouter()
ai_engine = AIEngine()


@router.post("/", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    """Process a natural language query and return AI-generated response"""
    start_time = time.time()
    
    try:
        # Process query through AI engine
        result = await ai_engine.process_query(
            query=request.query,
            domain=request.domain,
            include_predictions=request.include_predictions
        )
        
        processing_time = (time.time() - start_time) * 1000
        
        return QueryResponse(
            query=request.query,
            response=result["response"],
            insights=result["insights"],
            predictions=result["predictions"],
            data_summary=result["data_summary"],
            processing_time_ms=processing_time,
            sources=result["sources"]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")


@router.get("/suggestions")
async def get_query_suggestions():
    """Get suggested queries for demo purposes"""
    suggestions = [
        {
            "category": "Finance",
            "queries": [
                "Show me high-risk transactions from the last 24 hours",
                "What's the current fraud risk level?",
                "Identify any payment reconciliation issues",
                "Which payment providers have the most discrepancies?"
            ]
        },
        {
            "category": "HR",
            "queries": [
                "Which teams are at risk of burnout this month?",
                "Show employees with declining performance",
                "What's the average tenure by department?",
                "Identify flight risk for top performers"
            ]
        },
        {
            "category": "Partners",
            "queries": [
                "Predict which partners might churn in the next quarter",
                "Show me partners with declining engagement",
                "What's our partner revenue concentration risk?",
                "Identify partners stuck in onboarding"
            ]
        },
        {
            "category": "Cross-Domain",
            "queries": [
                "What are the top 3 risks across all business units?",
                "Give me an executive summary of critical issues",
                "Compare risk levels across Finance, HR, and Partners",
                "What urgent actions should I take today?"
            ]
        }
    ]
    
    return {"suggestions": suggestions}


@router.post("/quick")
async def quick_query(query: str):
    """Simplified query endpoint for quick searches"""
    request = QueryRequest(query=query)
    return await process_query(request)
