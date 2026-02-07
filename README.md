# Deriv Enterprise Intelligence Agent

<div align="center">

![Project Banner](https://img.shields.io/badge/Deriv_AI-Enterprise_Intelligence-6366f1?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cGF0aCBkPSJNMTIgMkw0IDZMMTIgMTBMMjAgNkwxMiAyeiIgZmlsbD0id2hpdGUiLz48cGF0aCBkPSJNNCA4TDEyIDEyTDIwIDgiIHN0cm9rZT0id2hpdGUiIHN0cm9rZS13aWR0aD0iMiIvPjxwYXRoIGQ9Ik00IDE0TDEyIDE4TDIwIDE0IiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIiLz48L3N2Zz4=)

**Cross-domain AI intelligence platform for real-time insights, predictions, and decision recommendations**

[🚀 Live Demo](https://deriv-intelligence.vercel.app) | [📖 Documentation](#documentation) | [🎥 Video Demo](#demo-video)

</div>

---

## 🎯 Problem Statement

Enterprise organizations like Deriv struggle with:
- **Data silos** across Finance, HR, Partners, and Operations
- **Delayed decision-making** due to manual data analysis
- **Risk blindspots** from disparate monitoring systems
- **Reactive response** to critical business issues

## 💡 Solution

**Deriv Enterprise Intelligence Agent** is a cross-domain AI platform that:
- **Unifies data** from client, finance, partner, operations, and compliance systems
- **Surfaces real-time insights** using advanced AI/LLM capabilities
- **Predicts risks** before they become critical issues
- **Recommends actions** based on intelligent analysis

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🔍 **Natural Language Queries** | Ask business questions in plain English |
| 📊 **Real-time Dashboard** | Unified view of cross-domain metrics |
| ⚡ **Live Insights** | AI-generated alerts with severity levels |
| 📈 **Predictive Analytics** | Churn, fraud, and burnout risk predictions |
| 🤖 **LLM Integration** | Powered by OpenAI GPT-4 / Google Gemini |

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                      FRONTEND (React + Vite)                  │
│  ┌──────────┐  ┌─────────────────┐  ┌──────────────────────┐ │
│  │ Dashboard │  │ Query Interface │  │   Insights Panel    │ │
│  └──────────┘  └─────────────────┘  └──────────────────────┘ │
└────────────────────────────┬─────────────────────────────────┘
                             │
                     REST API / WebSocket
                             │
┌────────────────────────────┴─────────────────────────────────┐
│                     BACKEND (FastAPI)                         │
│  ┌───────────────┐  ┌────────────┐  ┌─────────────────────┐  │
│  │ Analytics API │  │ Query API  │  │   Insights API      │  │
│  └───────────────┘  └────────────┘  └─────────────────────┘  │
│                            │                                  │
│  ┌─────────────────────────┴─────────────────────────────┐   │
│  │              AI Engine (OpenAI / Gemini)               │   │
│  └────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────┘
                             │
    ┌────────────┬───────────┼───────────┬────────────┐
    │            │           │           │            │
┌───┴───┐  ┌─────┴─────┐ ┌───┴───┐ ┌─────┴─────┐ ┌────┴────┐
│Finance│  │    HR     │ │Partner│ │  Trading  │ │   Ops   │
│ Data  │  │   Data    │ │ Data  │ │    Data   │ │   Data  │
└───────┘  └───────────┘ └───────┘ └───────────┘ └─────────┘
```

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | React 18, Vite, CSS3 (Dark Theme) |
| **Backend** | FastAPI, Python 3.11+ |
| **AI/LLM** | OpenAI GPT-4 / Google Gemini |
| **Data** | Pandas, NumPy, Faker (synthetic data) |
| **Real-time** | WebSockets |
| **Deployment** | Vercel (Frontend), Railway (Backend) |

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- OpenAI API Key (optional, works in demo mode)

### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment (optional, for LLM)
cp .env.example .env
# Edit .env with your OPENAI_API_KEY

# Run the server
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

### Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 📋 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/analytics/dashboard` | GET | Dashboard statistics |
| `/api/analytics/domain/{domain}` | GET | Domain-specific metrics |
| `/api/insights/` | GET | AI-generated insights |
| `/api/insights/critical` | GET | Critical alerts only |
| `/api/query/` | POST | Natural language query |
| `/api/query/suggestions` | GET | Query suggestions |

## 🎮 Demo Scenarios

### 1. Financial Risk Detection
```
Query: "Show me high-risk transactions from the last 24 hours"
```
Identifies unusual transaction patterns, flags potential fraud, provides risk scores.

### 2. HR Intelligence
```
Query: "Which teams are at risk of burnout this month?"
```
Analyzes workload metrics, identifies at-risk teams, suggests interventions.

### 3. Partner Churn Prediction
```
Query: "Predict which partners might churn in the next quarter"
```
ML model predictions with explanations and retention strategies.

### 4. Executive Summary
```
Query: "What are the top 3 risks across all business units?"
```
Unified view of critical issues requiring immediate attention.

## 📊 Judging Criteria Alignment

| Criteria | How We Address It |
|----------|-------------------|
| **Application of Technology** | Advanced LLM integration, real-time processing, cross-domain analytics |
| **Presentation** | Modern UI with dark theme, clear visualizations, intuitive navigation |
| **Business Value** | Addresses real enterprise pain points across Finance, HR, and Partners |
| **Originality** | Unique cross-domain intelligence approach with natural language interface |

## 👥 Team

| Name | Role | Contact |
|------|------|---------|
| MD Shafi Uddin | Full Stack AI Developer | [mdshafiuddin935@gmail.com](mailto:mdshafiuddin935@gmail.com) |

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">

**Built with ❤️ for Deriv AI Talent Sprint Hackathon 2026**

[Deriv](https://deriv.com) · [Lablab.ai](https://lablab.ai)

</div>
