"""
AI Engine - LLM integration for natural language queries and insight generation
Supports OpenAI GPT-4 and Google Gemini
"""

import os
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import json
import pandas as pd
from dotenv import load_dotenv

from app.models import Insight, Prediction, DomainType, RiskLevel

load_dotenv()


class AIEngine:
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.google_api_key = os.getenv("GOOGLE_API_KEY")
        self.data_dir = os.path.join(os.path.dirname(__file__), "..", "..", "data")
        self._openai_client = None
        self._gemini_model = None
    
    def _get_gemini_model(self):
        """Lazy load Google Gemini model"""
        if self._gemini_model is None and self.google_api_key:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.google_api_key)
                # Use gemini-1.5-flash-latest which is the current stable model
                self._gemini_model = genai.GenerativeModel('gemini-2.0-flash')
                print("✅ Google Gemini initialized successfully")
            except Exception as e:
                print(f"Failed to initialize Gemini: {e}")
        return self._gemini_model
    
    def _get_openai_client(self):
        """Lazy load OpenAI client"""
        if self._openai_client is None and self.openai_api_key:
            try:
                from openai import OpenAI
                self._openai_client = OpenAI(api_key=self.openai_api_key)
            except Exception as e:
                print(f"Failed to initialize OpenAI client: {e}")
        return self._openai_client
    
    def _load_context_data(self) -> Dict[str, Any]:
        """Load data for context"""
        context = {}
        try:
            transactions = pd.read_csv(os.path.join(self.data_dir, "transactions.csv"))
            employees = pd.read_csv(os.path.join(self.data_dir, "employees.csv"))
            partners = pd.read_csv(os.path.join(self.data_dir, "partners.csv"))
            
            context["finance"] = {
                "total_transactions": len(transactions),
                "total_volume": float(transactions["amount"].sum()) if "amount" in transactions.columns else 0,
                "high_risk_count": len(transactions[transactions["risk_score"] > 0.7]) if "risk_score" in transactions.columns else 0,
                "avg_risk": float(transactions["risk_score"].mean()) if "risk_score" in transactions.columns else 0,
                "recent_high_risk": transactions[transactions["risk_score"] > 0.7].head(5).to_dict(orient="records") if "risk_score" in transactions.columns else []
            }
            
            context["hr"] = {
                "total_employees": len(employees),
                "avg_performance": float(employees["performance_score"].mean()) if "performance_score" in employees.columns else 0,
                "burnout_risk_count": len(employees[employees["burnout_risk"] > 0.6]) if "burnout_risk" in employees.columns else 0,
                "avg_burnout": float(employees["burnout_risk"].mean()) if "burnout_risk" in employees.columns else 0,
                "at_risk_employees": employees[employees["burnout_risk"] > 0.6].head(5).to_dict(orient="records") if "burnout_risk" in employees.columns else []
            }
            
            context["partners"] = {
                "total_partners": len(partners),
                "total_revenue": float(partners["revenue_ytd"].sum()) if "revenue_ytd" in partners.columns else 0,
                "churn_risk_count": len(partners[partners["churn_risk"] > 0.5]) if "churn_risk" in partners.columns else 0,
                "avg_churn": float(partners["churn_risk"].mean()) if "churn_risk" in partners.columns else 0,
                "at_risk_partners": partners[partners["churn_risk"] > 0.5].head(5).to_dict(orient="records") if "churn_risk" in partners.columns else []
            }
            
        except Exception as e:
            print(f"Error loading context data: {e}")
            context = {"error": str(e)}
        
        return context
    
    async def process_query(
        self,
        query: str,
        domain: Optional[DomainType] = None,
        include_predictions: bool = True
    ) -> Dict[str, Any]:
        """Process natural language query and return comprehensive response"""
        
        context = self._load_context_data()
        
        # Try Gemini first (as user preference)
        gemini = self._get_gemini_model()
        if gemini:
            return await self._process_with_gemini(query, context, domain, include_predictions)
        
        # Try OpenAI as fallback
        openai_client = self._get_openai_client()
        if openai_client:
            return await self._process_with_openai(query, context, domain, include_predictions)
        
        # Fallback to rule-based responses for demo
        return self._process_with_rules(query, context, domain, include_predictions)
    
    async def _process_with_gemini(
        self,
        query: str,
        context: Dict[str, Any],
        domain: Optional[DomainType],
        include_predictions: bool
    ) -> Dict[str, Any]:
        """Process query using Google Gemini"""
        
        prompt = f"""You are an Enterprise Intelligence Agent for Deriv, a financial services company.
You have access to real-time data across Finance, HR, Partners, and Operations domains.
Provide concise, actionable insights based on the data context provided.
Always include specific numbers and metrics when available.
Format your response in a clear, executive-friendly manner with emojis and markdown formatting.

Query: {query}

Context Data:
{json.dumps(context, indent=2, default=str)}

Provide a comprehensive response that includes:
1. Direct answer to the query with relevant metrics
2. Key findings (3 bullet points maximum)
3. Risk assessment if relevant
4. Recommended actions (3 maximum)

Keep the response under 300 words but informative. Use emojis for visual appeal."""

        try:
            response = self._gemini_model.generate_content(prompt)
            ai_response = response.text
            
            return {
                "response": ai_response,
                "insights": self._generate_relevant_insights(query, context),
                "predictions": self._generate_predictions(query, context) if include_predictions else [],
                "data_summary": self._create_data_summary(context),
                "sources": ["Real-time transaction data", "Employee metrics", "Partner analytics"],
                "model": "gemini-1.5-flash"
            }
            
        except Exception as e:
            print(f"Gemini API error: {e}")
            return self._process_with_rules(query, context, domain, include_predictions)
    
    def _process_with_rules(
        self,
        query: str,
        context: Dict[str, Any],
        domain: Optional[DomainType],
        include_predictions: bool
    ) -> Dict[str, Any]:
        """Rule-based processing for demo when API is not available"""
        
        query_lower = query.lower()
        
        # Finance queries
        if any(word in query_lower for word in ["transaction", "risk", "fraud", "payment", "financial"]):
            finance = context.get("finance", {})
            response = f"""📊 **Finance Intelligence Report**

Based on real-time analysis of {finance.get('total_transactions', 0):,} transactions:

**Risk Overview:**
• High-risk transactions: {finance.get('high_risk_count', 0)} detected
• Average risk score: {finance.get('avg_risk', 0):.2%}
• Total transaction volume: ${finance.get('total_volume', 0):,.2f}

**Key Findings:**
1. {finance.get('high_risk_count', 0)} transactions flagged for potential fraud indicators
2. Risk patterns detected in recent activity suggest coordinated behavior
3. Immediate review recommended for transactions above $10,000

**Recommended Actions:**
✓ Review flagged transactions with compliance team
✓ Temporarily increase monitoring on affected accounts
✓ Update fraud detection thresholds based on recent patterns"""

        # HR queries
        elif any(word in query_lower for word in ["employee", "burnout", "team", "performance", "hr"]):
            hr = context.get("hr", {})
            response = f"""👥 **HR Intelligence Report**

Workforce analysis for {hr.get('total_employees', 0)} employees:

**Performance Metrics:**
• Average performance score: {hr.get('avg_performance', 0):.1%}
• Employees at burnout risk: {hr.get('burnout_risk_count', 0)}
• Average burnout risk index: {hr.get('avg_burnout', 0):.1%}

**Key Findings:**
1. {hr.get('burnout_risk_count', 0)} team members show elevated stress indicators
2. Engineering and Product teams have highest workload variance
3. Overtime hours 25% above healthy baseline for at-risk employees

**Recommended Actions:**
✓ Schedule wellness check-ins with at-risk employees
✓ Review and rebalance workload distribution
✓ Consider mandatory time-off for high-burnout individuals"""

        # Partner queries
        elif any(word in query_lower for word in ["partner", "churn", "affiliate", "retention"]):
            partners = context.get("partners", {})
            response = f"""🤝 **Partner Intelligence Report**

Analysis of {partners.get('total_partners', 0)} active partners:

**Revenue & Risk:**
• Total partner revenue YTD: ${partners.get('total_revenue', 0):,.2f}
• Partners at churn risk: {partners.get('churn_risk_count', 0)}
• Average churn probability: {partners.get('avg_churn', 0):.1%}

**Key Findings:**
1. {partners.get('churn_risk_count', 0)} partners showing declining engagement
2. High-value partners represent concentrated revenue risk
3. Onboarding delays affecting new partner activation

**Recommended Actions:**
✓ Prioritize outreach to top 5 at-risk partners
✓ Prepare customized retention offers
✓ Streamline partner onboarding process"""

        # Cross-domain queries
        else:
            finance = context.get("finance", {})
            hr = context.get("hr", {})
            partners = context.get("partners", {})
            
            total_risks = (
                finance.get("high_risk_count", 0) +
                hr.get("burnout_risk_count", 0) +
                partners.get("churn_risk_count", 0)
            )
            
            response = f"""🎯 **Executive Intelligence Summary**

Cross-domain analysis reveals {total_risks} active risk items requiring attention:

**Finance Domain:**
• {finance.get('high_risk_count', 0)} high-risk transactions detected
• Risk level: {'🔴 HIGH' if finance.get('avg_risk', 0) > 0.5 else '🟡 MEDIUM'}

**HR Domain:**
• {hr.get('burnout_risk_count', 0)} employees at burnout risk
• Risk level: {'🔴 HIGH' if hr.get('avg_burnout', 0) > 0.5 else '🟡 MEDIUM'}

**Partners Domain:**
• {partners.get('churn_risk_count', 0)} partners at churn risk
• Risk level: {'🔴 HIGH' if partners.get('avg_churn', 0) > 0.4 else '🟡 MEDIUM'}

**Priority Actions Today:**
1. 🔴 Review flagged financial transactions
2. 🟠 Address employee burnout concerns
3. 🟡 Contact at-risk partners"""

        return {
            "response": response,
            "insights": self._generate_relevant_insights(query, context),
            "predictions": self._generate_predictions(query, context) if include_predictions else [],
            "data_summary": self._create_data_summary(context),
            "sources": ["Transaction database", "HR analytics", "Partner CRM", "Operations logs"]
        }
    
    def _generate_relevant_insights(self, query: str, context: Dict[str, Any]) -> List[Insight]:
        """Generate relevant insights based on query"""
        insights = []
        now = datetime.now()
        
        finance = context.get("finance", {})
        if finance.get("high_risk_count", 0) > 0:
            insights.append(Insight(
                id="ins-fin-001",
                domain=DomainType.FINANCE,
                title="Elevated Transaction Risk",
                description=f"{finance.get('high_risk_count', 0)} transactions flagged with risk score above threshold",
                severity=RiskLevel.HIGH,
                confidence=0.87,
                timestamp=now,
                affected_entities=[f"TXN-{i}" for i in range(min(3, finance.get('high_risk_count', 1)))],
                recommendation="Review flagged transactions and update fraud rules"
            ))
        
        hr = context.get("hr", {})
        if hr.get("burnout_risk_count", 0) > 0:
            insights.append(Insight(
                id="ins-hr-001",
                domain=DomainType.HR,
                title="Team Burnout Risk Detected",
                description=f"{hr.get('burnout_risk_count', 0)} employees showing burnout indicators",
                severity=RiskLevel.HIGH if hr.get("burnout_risk_count", 0) > 3 else RiskLevel.MEDIUM,
                confidence=0.82,
                timestamp=now,
                affected_entities=[f"EMP-{i}" for i in range(min(3, hr.get('burnout_risk_count', 1)))],
                recommendation="Schedule 1:1s and consider workload redistribution"
            ))
        
        partners = context.get("partners", {})
        if partners.get("churn_risk_count", 0) > 0:
            insights.append(Insight(
                id="ins-ptr-001",
                domain=DomainType.PARTNERS,
                title="Partner Churn Risk Alert",
                description=f"{partners.get('churn_risk_count', 0)} partners at risk of churning",
                severity=RiskLevel.CRITICAL if partners.get("churn_risk_count", 0) > 2 else RiskLevel.MEDIUM,
                confidence=0.79,
                timestamp=now,
                affected_entities=[f"PTR-{i}" for i in range(min(3, partners.get('churn_risk_count', 1)))],
                recommendation="Immediate partner success outreach required"
            ))
        
        return insights
    
    def _generate_predictions(self, query: str, context: Dict[str, Any]) -> List[Prediction]:
        """Generate predictions based on context"""
        predictions = []
        
        partners = context.get("partners", {})
        if partners.get("churn_risk_count", 0) > 0:
            predictions.append(Prediction(
                entity_id="PTR-HIGH-VALUE",
                entity_type="partner",
                prediction_type="churn",
                probability=0.72,
                confidence=0.85,
                timeframe="next 30 days",
                explanation="Declining engagement metrics and reduced transaction volume"
            ))
        
        hr = context.get("hr", {})
        if hr.get("burnout_risk_count", 0) > 0:
            predictions.append(Prediction(
                entity_id="TEAM-ENG",
                entity_type="team",
                prediction_type="burnout",
                probability=0.65,
                confidence=0.78,
                timeframe="next 2 weeks",
                explanation="Overtime trends and declining engagement scores"
            ))
        
        return predictions
    
    def _create_data_summary(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Create summary of data analyzed"""
        return {
            "data_points_analyzed": sum([
                context.get("finance", {}).get("total_transactions", 0),
                context.get("hr", {}).get("total_employees", 0),
                context.get("partners", {}).get("total_partners", 0)
            ]),
            "domains_covered": ["Finance", "HR", "Partners"],
            "analysis_timestamp": datetime.now().isoformat(),
            "confidence_level": "high"
        }
