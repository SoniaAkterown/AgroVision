<p align="center">
  <img src="https://cdn.vectorstock.com/i/500p/69/24/farm-amp-gear-logo-icon-vector-47296924.jpg" alt="AgroVision logo" width="120">
</p>

<h1 align="center">AgroVision AI 🌱</h1>

<h3 align="center">A smart agriculture information platform for farmers, buyers, and agricultural experts</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.11">
  <img src="https://img.shields.io/badge/FastAPI-0.115.0-009688?style=flat&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/SQLAlchemy-2.0.35-D71F00?style=flat" alt="SQLAlchemy">
  <img src="https://img.shields.io/badge/Deploy-Render-46E3B7?style=flat&logo=render&logoColor=black" alt="Render">
</p>

<p align="center">
  <a href="https://agrovision-9zrs.onrender.com"><strong>🌐 Open AgroVision</strong></a> •
  <a href="https://agrovision-9zrs.onrender.com/docs"><strong>📡 API documentation</strong></a>
</p>

---

## About

AgroVision AI is a bilingual web platform prototype for agriculture in Bangladesh. Its pages bring together crop and soil guidance, irrigation estimates, grain quality records, market information, weather summaries, insurance claims, and expert review workflows.

The interface is built with HTML, Tailwind CSS, and JavaScript. A FastAPI service provides the REST API and serves the frontend from the same Render deployment.

> **Prototype notice:** Some recommendations, forecasts, market prices, and AI-labelled results are illustrative demo content. Verify agricultural decisions with local experts and current official guidance.

## Features

| Area | What it provides |
| --- | --- |
| Soil | Soil score and fertilizer recommendations from submitted measurements |
| Irrigation | Water-use and cost estimates for supported crops and pump types |
| Crop diagnosis | Demo disease guidance and an expert-review queue |
| Grain quality | Quality scoring, inventory records, and QR batch verification |
| Marketplace | Sample market prices and buyer order records |
| Insurance | Claim submission and claim listing |
| Weather | Sample district forecast and risk information |
| Assistant | Rule-based Bangla and English responses to common agriculture questions |
| User access | Farmer registration and login endpoints |

## Technology

- **API:** Python 3.11, FastAPI, Uvicorn, Pydantic
- **Data:** SQLAlchemy, PostgreSQL on Render, SQLite by default for local development
- **Web UI:** HTML, Tailwind CSS CDN, and vanilla JavaScript
- **Hosting:** Docker-based Render web service

## Repository layout

```text
AgroVision/
├── backend/
│   ├── main.py             # API routes and frontend hosting
│   ├── database.py         # SQLAlchemy engine and sessions
│   ├── models.py           # Database tables
│   ├── api-client.js       # Frontend API helper functions
│   └── requirements.txt
├── frontend/               # Static HTML pages
├── Dockerfile              # Root-context Render image
└── render.yaml             # Render Blueprint configuration
```

## Run locally

Use Python 3.11. From the repository root:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

On macOS or Linux, activate the environment with:

```bash
source .venv/bin/activate
```

Then open:

- Web app: <http://127.0.0.1:8000>
- API docs: <http://127.0.0.1:8000/docs>
- Health check: <http://127.0.0.1:8000/health>

Without a database setting, the API creates `backend/agrovision.db` using SQLite and adds sample records at startup.

## Database configuration

To use PostgreSQL, set `DATABASE_URL` before starting the API:

```powershell
$env:DATABASE_URL = "postgresql://USER:PASSWORD@HOST:5432/DATABASE"
```

Keep database credentials private; do not commit them to the repository. Render supplies `DATABASE_URL` through the Blueprint database connection.

## API routes

| Method | Route | Purpose |
| --- | --- | --- |
| `GET` | `/health` | Deployment health check |
| `POST` | `/api/auth/register` | Register a user |
| `POST` | `/api/auth/login` | Authenticate a user |
| `GET` | `/api/dashboard/overview` | Dashboard totals and sample weather |
| `POST` | `/api/soil/analyze` | Score soil measurements |
| `POST` | `/api/irrigation/calculate` | Estimate irrigation needs |
| `POST` | `/api/cropshield/diagnose` | Create a crop diagnosis record |
| `GET` | `/api/expert/queue` | List diagnoses for expert review |
| `POST` | `/api/expert/approve` | Mark a diagnosis reviewed |
| `POST` | `/api/grain/analyze` | Score grain and optionally save a batch |
| `GET` | `/api/grain/batches` | List stored grain batches |
| `GET` | `/api/grain/verify/{batch_code}` | Verify a grain batch |
| `GET` | `/api/market/prices` | Return sample market prices |
| `POST` | `/api/market/orders` | Submit a buyer order |
| `POST` | `/api/insurance/claims` | Submit an insurance claim |
| `GET` | `/api/weather/forecast` | Return a sample district forecast |
| `POST` | `/api/ai/rag-chat` | Get a rule-based assistant response |

Interactive request schemas and responses are available at `/docs`.

## Deploy on Render

The repository includes a root-level `render.yaml` and `Dockerfile`. Connect the GitHub repository to Render and deploy the Blueprint from the repository root. The web service serves the frontend and API together; the Blueprint also defines a PostgreSQL database.

The deployment health check uses `/health`.

## Security

AgroVision is a demonstration project. Do not submit real passwords, identity numbers, payment details, or other sensitive personal information.

Please report security issues privately through GitHub's private vulnerability reporting for this repository, if enabled. Avoid posting vulnerability details or sensitive data in a public issue.

## License

This project is licensed under the Apache License, Version 2.0. See the
[full license text](https://www.apache.org/licenses/LICENSE-2.0).
