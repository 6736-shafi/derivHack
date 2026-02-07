"""
Synthetic Data Generator - Creates realistic demo data for all domains
"""

import os
import random
from datetime import datetime, timedelta
from faker import Faker
import pandas as pd
import numpy as np

fake = Faker()
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")


def ensure_data_dir():
    """Ensure data directory exists"""
    os.makedirs(DATA_DIR, exist_ok=True)


def generate_transactions(n: int = 500) -> pd.DataFrame:
    """Generate realistic transaction data"""
    
    transaction_types = ["deposit", "withdrawal", "transfer", "payment", "trade"]
    currencies = ["USD", "EUR", "GBP", "AUD", "JPY"]
    statuses = ["completed", "pending", "flagged", "declined"]
    
    data = []
    now = datetime.now()
    
    for i in range(n):
        # Create realistic risk scoring
        amount = random.expovariate(1/5000) + 100  # Exponential distribution for realistic amounts
        
        # Higher amounts have higher base risk
        base_risk = min(0.3 + (amount / 100000), 0.7)
        
        # Add random variation
        risk_score = max(0.1, min(0.99, base_risk + random.gauss(0, 0.15)))
        
        # About 15% should be high risk for demo
        if random.random() < 0.15:
            risk_score = max(0.7, risk_score)
        
        status = "flagged" if risk_score > 0.75 else random.choices(
            statuses, weights=[0.85, 0.08, 0.05, 0.02]
        )[0]
        
        data.append({
            "id": f"TXN-{10000 + i}",
            "timestamp": (now - timedelta(hours=random.randint(0, 168))).isoformat(),
            "amount": round(amount, 2),
            "currency": random.choice(currencies),
            "type": random.choice(transaction_types),
            "status": status,
            "risk_score": round(risk_score, 4),
            "account_id": f"ACC-{random.randint(1000, 9999)}",
            "description": fake.sentence(nb_words=6),
            "ip_address": fake.ipv4(),
            "country": fake.country_code()
        })
    
    return pd.DataFrame(data)


def generate_employees(n: int = 150) -> pd.DataFrame:
    """Generate realistic employee data"""
    
    departments = ["Engineering", "Product", "Sales", "Marketing", "Operations", "Finance", "HR", "Legal"]
    roles = ["Junior", "Mid-level", "Senior", "Lead", "Manager", "Director"]
    
    data = []
    
    for i in range(n):
        department = random.choice(departments)
        
        # Engineering and Product have higher burnout tendency
        if department in ["Engineering", "Product"]:
            burnout_base = 0.4 + random.gauss(0, 0.15)
        else:
            burnout_base = 0.25 + random.gauss(0, 0.12)
        
        burnout_risk = max(0.1, min(0.95, burnout_base))
        
        # About 12% at high burnout risk for demo
        if random.random() < 0.12:
            burnout_risk = max(0.65, burnout_risk)
        
        # Performance tends to be inversely correlated with burnout
        performance_base = 0.75 - (burnout_risk * 0.3) + random.gauss(0, 0.1)
        performance_score = max(0.3, min(0.98, performance_base))
        
        tenure = random.randint(1, 120)
        
        data.append({
            "id": f"EMP-{100 + i}",
            "name": fake.name(),
            "email": fake.company_email(),
            "department": department,
            "role": random.choice(roles),
            "tenure_months": tenure,
            "performance_score": round(performance_score, 4),
            "burnout_risk": round(burnout_risk, 4),
            "overtime_hours_weekly": round(max(0, 5 + burnout_risk * 15 + random.gauss(0, 3)), 1),
            "engagement_score": round(max(0.2, min(1.0, 0.8 - burnout_risk * 0.3 + random.gauss(0, 0.1))), 4),
            "last_vacation_days": random.randint(0, 180),
            "manager_id": f"EMP-{random.randint(100, 120)}" if random.random() > 0.1 else None
        })
    
    return pd.DataFrame(data)


def generate_partners(n: int = 80) -> pd.DataFrame:
    """Generate realistic partner data"""
    
    partner_types = ["IB", "Affiliate", "White Label", "API Partner", "Referral"]
    regions = ["EMEA", "APAC", "Americas", "UK", "MENA"]
    
    data = []
    now = datetime.now()
    
    for i in range(n):
        # Revenue follows power law distribution
        revenue = random.expovariate(1/50000) + 5000
        
        # Higher revenue partners have lower churn risk generally
        base_churn = max(0.1, 0.5 - (revenue / 500000) + random.gauss(0, 0.15))
        
        # About 18% at high churn risk for demo
        if random.random() < 0.18:
            base_churn = max(0.55, base_churn)
        
        churn_risk = max(0.05, min(0.95, base_churn))
        
        # Engagement inversely correlated with churn
        engagement = max(0.2, min(1.0, 0.8 - churn_risk * 0.4 + random.gauss(0, 0.1)))
        
        last_activity_days = int(max(0, churn_risk * 30 + random.gauss(0, 5)))
        
        data.append({
            "id": f"PTR-{1000 + i}",
            "name": fake.company(),
            "type": random.choice(partner_types),
            "region": random.choice(regions),
            "revenue_ytd": round(revenue, 2),
            "churn_risk": round(churn_risk, 4),
            "engagement_score": round(engagement, 4),
            "client_count": random.randint(10, 5000),
            "last_activity": (now - timedelta(days=last_activity_days)).isoformat(),
            "contract_renewal": (now + timedelta(days=random.randint(30, 365))).isoformat(),
            "tier": "Gold" if revenue > 100000 else "Silver" if revenue > 30000 else "Bronze",
            "account_manager": fake.name()
        })
    
    return pd.DataFrame(data)


def generate_all_data():
    """Generate all synthetic datasets"""
    ensure_data_dir()
    
    print("Generating transactions...")
    transactions = generate_transactions(500)
    transactions.to_csv(os.path.join(DATA_DIR, "transactions.csv"), index=False)
    print(f"  ✓ {len(transactions)} transactions generated")
    
    print("Generating employees...")
    employees = generate_employees(150)
    employees.to_csv(os.path.join(DATA_DIR, "employees.csv"), index=False)
    print(f"  ✓ {len(employees)} employees generated")
    
    print("Generating partners...")
    partners = generate_partners(80)
    partners.to_csv(os.path.join(DATA_DIR, "partners.csv"), index=False)
    print(f"  ✓ {len(partners)} partners generated")
    
    return {
        "transactions": len(transactions),
        "employees": len(employees),
        "partners": len(partners)
    }


if __name__ == "__main__":
    result = generate_all_data()
    print(f"\nAll data generated: {result}")
