Markdown<p align="center">
  <img src="https://img.icons8.com/fluency/160/wheat.png" alt="AgroVision AI Logo" width="130">
</p>

<h1 align="center">AgroVision AI 🌾</h1>

<h3 align="center">Zero-IoT Intelligent Agriculture & Supply Chain Ecosystem for Bangladesh (Multi-Agent, Satellite NDVI & Predictive ML)</h3>

<p align="center">
  <img src="https://img.shields.io/github/stars/SoniaAkterown/AgroVision?style=flat&logo=github&color=yellow" alt="Stars">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-0.115.0-009688?style=flat&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/LangGraph-Multi--Agent-1C3C3C?style=flat" alt="LangGraph">
  <img src="https://img.shields.io/badge/FastMCP-Tool_Server-6366F1?style=flat" alt="FastMCP">
  <img src="https://img.shields.io/badge/Graph--RAG-BARC_%26_BRRI-059669?style=flat" alt="Graph-RAG">
  <img src="https://img.shields.io/badge/Satellite-Sentinel--2_NDVI-0284C7?style=flat" alt="Sentinel-2">
  <img src="https://img.shields.io/badge/PostgreSQL-PostGIS_%2B_pgvector-316192?style=flat&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=flat&logo=tailwind-css&logoColor=white" alt="Tailwind CSS">
  <img src="https://img.shields.io/badge/Deployed_on-Render-46E3B7?style=flat&logo=render&logoColor=black" alt="Render">
</p>

<p align="center">
  <a href="https://github.com/SoniaAkterown/AgroVision"><strong>📦 GitHub Repository</strong></a> •
  <a href="#-a-to-z-system-workflow"><strong>🏗️ A-to-Z Architecture</strong></a> •
  <a href="#-judge--demo-walkthrough"><strong>🎮 Judge Demo Walkthrough</strong></a>
</p>

---

## Author & Maintainer 👩‍💻

<p align="center">
  <a href="https://github.com/SoniaAkterown">
    <img src="https://github.com/SoniaAkterown.png" width="75px;" style="border-radius: 50%;" alt="Sonia Akter"/>
  </a>
</p>
<p align="center">
  <strong>Sonia Akter</strong> — Full-Stack AI Engineer & Deep Learning Researcher<br>
  <a href="https://soniaakterown.github.io/SoniaAkter.github.io/">Portfolio</a> •
  <a href="https://linkedin.com/in/sonia-akter-80747a392">LinkedIn</a> •
  <a href="https://www.youtube.com/@FailureCoder">Failure Coder (YouTube)</a>
</p>

---

# 🌾 AgroVision AI

**AgroVision AI** is a **Bangladesh-centric, Zero-IoT Smart Agriculture & Supply Chain Platform** built around Bangladesh's **30 Agro-Ecological Zones (AEZ)**, local mandi ecosystems, and national agricultural research standards (**BARC, BRRI, BARI, DAE, DAM, BMD**). 

Instead of requiring expensive field hardware, AgroVision AI fuses **Sentinel-2 Satellite Remote Sensing (NDVI/NDWI)**, **Hierarchical Multi-Agent Orchestration (LangGraph + FastMCP)**, **Explainable Crop Vision (CNN + Grad-CAM++)**, **Time-Series Market Forecasting**, and **SHA-256 QR Grain Traceability** into a unified bilingual (**বাংলা & English**) ecosystem for farmers, buyers, agricultural officers, and administrators.

---

## 🎯 Core 4-Pillar Innovation

1. **🛰️ Zero-IoT Satellite & Weather Intelligence:** Replaces costly ground sensors with **Sentinel-2 NDVI/NDWI** satellite indices, **FAO-56 Evapotranspiration**, and **PostGIS** district/upazila flood & drought heatmaps.
2. **🤖 Agentic AI & MCP Mesh:** Orchestrates specialized agents via **LangGraph** and **FastMCP** with a **Critic Guardrail Agent** to prevent hallucinated pesticide/fertilizer dosages.
3. **🔬 Explainable Deep Vision + Human-in-the-Loop:** Detects crop diseases with **Grad-CAM++** heatmaps and routes prescriptions to **DAE Agricultural Experts** for verification and **Active Learning**.
4. **🔗 Farm-to-Mandi Trust & Parametric Insurance:** Issues tamper-proof **SHA-256 Merkle QR Grain Passports**, forecasts 30-day mandi prices, and automates **bKash/Nagad** crop insurance claims.

---

## 🏗️ A-to-Z System Workflow

```text
[1. MULTIMODAL & OFFLINE-FIRST UI] (12 Bilingual Modules • Bangla Voice • Leaflet GeoJSON Maps)
                      │
                      ▼ (REST JSON / Multipart Image / WebSockets)
[2. FASTAPI GATEWAY & ASYNC EVENT BUS] (JWT Auth • Redis Queue • Background Satellite & QR Workers)
                      │
                      ▼
[3. LANGGRAPH SUPERVISOR & FASTMCP TOOL SERVER]
   ├──► [MCP Tool: Satellite & Weather] ──► Sentinel-2 (NDVI/NDWI) + BMD/Open-Meteo + PostGIS Map
   ├──► [Agent: Graph-RAG & LLM] ─────────► Neo4j + pgvector (BARC/BRRI/BARI Manuals) + Gemini/Llama
   ├──► [Agent: Vision & XAI] ────────────► Tri-Backbone CNN + Grad-CAM++ (Leaf Disease & Flood Damage)
   └──► [Agent: Agro-Quant ML] ───────────► XGBoost (Soil/Irrigation) + TFT (Price) + Survival ML (Grain)
                      │
                      ▼
[4. CRITIC GUARDRAIL & HUMAN-IN-THE-LOOP (DAE EXPERT)]
   ├──► Critic Agent: Validates safe chemical dosages & verifies facts against BARC/BRRI guidelines
   └──► Expert Portal (expert.html): Officer approval ──► Active Learning model refinement loop
                      │
                      ▼
[5. END-TO-END ACTION & TRACEABILITY]
   ├──► Farmer: Bangla voice/text advisory, irrigation schedule & instant bKash/Nagad claim payout
   ├──► Buyer: Scans SHA-256 QR Passport to verify moisture/grade & places digital escrow orders
   └──► Admin: Monitors SIR epidemic disease outbreak clusters & flood zones across 64 districts
✨ 12 Integrated Modules (Bilingual বাংলা / EN + Dark/Light Mode)Role / DomainModules & Capabilities1. Smart Cultivationindex.html (Landing & Role Hub) • farmer.html (Plot & Voice Dashboard) • soil.html (AEZ NPK/pH & XGBoost Fertilizer Dose) • Smart Irrigation.html (FAO-56 & RL Schedule)2. Vision & Climatecropshield.html (Leaf Disease CNN + Grad-CAM++ XAI) • weather.html (64-District PostGIS Flood/Drought Risk Map)3. Market & Traceabilitygrain.html (GrainGuard Grading + Survival Spoilage ML + SHA-256 QR) • farmpulse.html (DAM Live Mandi Prices + 30-Day TFT Forecast) • buyer.html (QR Verification & Escrow Orders)4. Finance, Ops & AIInsurance.html (VLM + Satellite Parametric Claim & bKash/Nagad Payout) • expert.html (DAE Officer Verification Queue) • admin.html (SIR Outbreak Heatmap) • ai-center.html (Multi-Agent RAG Hub)🛠️ Complete Technology StackBackend & Async: Python 3.11+, FastAPI 0.115.0, Uvicorn 0.30.6, Pydantic 2.9.2, Redis, CeleryAgentic AI & MCP: LangGraph, FastMCP (Model Context Protocol), Critic Guardrail AgentGenerative AI & RAG: Gemini / Llama-3.3, Graph-RAG (Neo4j + pgvector), BGE-M3 Embeddings, Whisper Bangla ASRML, Vision & Remote Sensing: PyTorch / ONNX (Tri-Backbone CNN + Swin Transformer + Grad-CAM++), XGBoost, Temporal Fusion Transformer (TFT), Cox Survival ML, Sentinel-2 API (NDVI/NDWI), FAO-56Database & Geospatial: PostgreSQL (PostGIS + pgvector), SQLAlchemy 2.0.35, SQLite fallback, Leaflet.js / GeoJSON, Chart.jsFrontend & DevOps: HTML5, Tailwind CSS, ES6+ PWA (IndexedDB Offline Sync), Docker, Render Cloud📁 Repository StructurePlaintextAgroVision/
├── frontend/
│   ├── index.html              # Public portal & role switcher
│   ├── farmer.html             # Farmer plot overview & Bangla voice assistant
│   ├── soil.html               # AEZ soil health analyzer & fertilizer predictor
│   ├── Smart Irrigation.html   # Zero-IoT evapotranspiration irrigation planner
│   ├── cropshield.html         # Crop disease scanner + Grad-CAM++ heatmap
│   ├── weather.html            # Bangladesh district flood/drought risk map
│   ├── farmpulse.html          # Live mandi prices & 30-day price forecast
│   ├── grain.html              # Grain quality grading & SHA-256 QR generator
│   ├── Insurance.html          # AI damage assessment & bKash/Nagad claim portal
│   ├── buyer.html              # QR passport verifier & bulk marketplace
│   ├── expert.html             # DAE agricultural officer verification queue
│   ├── admin.html              # National outbreak map & platform analytics
│   ├── ai-center.html          # Unified LangGraph + Graph-RAG chat hub
│   └── api-client.js           # Central REST, Map & Agent API client
├── backend/
│   ├── main.py                 # FastAPI routes, auth & static frontend hosting
│   ├── database.py             # PostgreSQL / SQLite connection & session manager
│   ├── models.py               # SQLAlchemy schemas (Users, Plots, Grain, Claims, Orders)
│   ├── agents.py               # LangGraph Supervisor, Critic & specialist sub-agents
│   ├── mcp_server.py           # FastMCP server for DB, Satellite, Weather & Mandi tools
│   ├── rag_engine.py           # BARC, BRRI & BARI hybrid Graph-RAG retrieval
│   ├── ml_predictor.py         # XGBoost, TFT price & Survival spoilage models
│   ├── vision_xai.py           # ONNX leaf disease inference & Grad-CAM++ overlay
│   └── requirements.txt        # Pinned Python dependencies
├── Dockerfile                  # Production multi-directory container build
├── render.yaml                 # Render Web Service + Managed PostgreSQL Blueprint
├── LICENSE                     # MIT License (Copyright 2026 Sonia Akter)
└── SECURITY.md                 # Vulnerability disclosure policy
🚀 Quick Start (Local & Cloud)Local SetupBashgit clone [https://github.com/SoniaAkterown/AgroVision.git](https://github.com/SoniaAkterown/AgroVision.git)
cd AgroVision/backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
Web App: http://127.0.0.1:8000Swagger API Docs: http://127.0.0.1:8000/docsOne-Click Render DeploymentPush to main with render.yaml and Dockerfile in the root directory—Render automatically provisions the Python Web Service and agrovision-db PostgreSQL instance with /health monitoring.🎮 Judge & Demo WalkthroughAEZ Soil & Zero-IoT Irrigation (soil.html & Smart Irrigation.html): Input NPK/pH values (e.g., Bogura AEZ) to generate BARC-aligned fertilizer doses and weather-adjusted irrigation schedules without any field hardware.Explainable Disease Triage (cropshield.html ➔ expert.html): Upload a potato/rice leaf photo to view AI disease confidence, Grad-CAM++ lesion focus, and approve the prescription from the DAE Expert Portal.SHA-256 Grain Passport (grain.html ➔ buyer.html): Grade a batch of BRRI Dhan-28 (12.1% moisture) to mint a cryptographic QR code (AV-BRRI28-902), then verify its authenticity and place a bulk order in the Buyer Portal.Parametric Crop Insurance (Insurance.html): Simulate flood/blight crop damage to generate an AI damage assessment and submit a claim for bKash/Nagad disbursement.Multi-Agent Bangla RAG (ai-center.html): Ask in Bangla—"আগামীকাল বৃষ্টি হলে আলু ক্ষেতে সার দেব কি না এবং এখন বাজারদর কত?"—to watch the Supervisor Agent combine live weather, BARC rules, and mandi prices.📜 License & SecurityLicense: Released under the MIT License.Security: See SECURITY.md for responsible vulnerability reporting.
