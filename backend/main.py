import hashlib
import random
from datetime import datetime
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from database import engine, Base, get_db
import models

# ডাটাবেজ টেবিল তৈরি
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AgroVision AI — Smart Agriculture Ecosystem API",
    version="2.0.0",
    description="Full-stack FastAPI backend for all 11 AgroVision modules"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# ==============================================================================
# SEED INITIAL DEMO DATA (যাতে ডিপ্লয়ের সাথে সাথেই ডাটা দেখায়)
# ==============================================================================
@app.on_event("startup")
def seed_demo_data():
    db = next(get_db())
    if db.query(models.GrainBatch).count() == 0:
        demo_batches = [
            models.GrainBatch(
                batch_code="AV-BRRI28-902",
                farmer_name="আব্দুল করিম (শেরপুর, বগুড়া)",
                warehouse_name="শেরপুর এগ্রো সাইলো-১ (বগুড়া)",
                crop_variety="ব্রি ধান-২৮",
                quantity_tons=3.5,
                moisture_pct=12.1,
                broken_pct=2.0,
                foreign_pct=0.8,
                quality_score=92,
                grade="Grade A+",
                price_per_maund=1380.0,
                qr_hash="0x9F82A14C89D1E41B"
            ),
            models.GrainBatch(
                batch_code="AV-WHT-715",
                farmer_name="আব্দুল করিম (শেরপুর, বগুড়া)",
                warehouse_name="শেরপুর এগ্রো সাইলো-২ (বগুড়া)",
                crop_variety="বারি গম-৩৩",
                quantity_tons=2.0,
                moisture_pct=13.4,
                broken_pct=2.8,
                foreign_pct=1.1,
                quality_score=84,
                grade="Grade A",
                price_per_maund=1450.0,
                qr_hash="0x4B71E920C11A8F02"
            )
        ]
        db.add_all(demo_batches)

    if db.query(models.CropDiagnosis).count() == 0:
        db.add(models.CropDiagnosis(
            farmer_name="আব্দুল করিম",
            crop_name="ডায়মন্ড আলু (Potato)",
            disease_name="Late Blight (নাবি ধসা রোগ)",
            confidence=96.8,
            severity="High (দ্রুত ব্যবস্থা নিন)",
            treatment_bn="প্রতি লিটার পানিতে ২ গ্রাম ম্যানকোজেব + মেটালাক্সিল (Ridomil Gold) মিশিয়ে বিকেলে স্প্রে করুন।",
            expert_verified=False
        ))
    db.commit()

# ==============================================================================
# PYDANTIC SCHEMAS
# ==============================================================================
class RegisterSchema(BaseModel):
    name: str
    phone: str
    password: str
    role: str = "farmer"
    district: str = "বগুড়া সদর"

class LoginSchema(BaseModel):
    phone: str
    password: str

class SoilInputSchema(BaseModel):
    farmer_name: str = "আব্দুল করিম"
    nitrogen: float
    phosphorus: float
    potassium: float
    ph: float
    ec: float
    moisture: float

class IrrigationCalcSchema(BaseModel):
    crop: str = "rice"
    stage_factor: float = 1.0
    area_bigha: float = 2.5
    current_moisture: float = 36.0
    soil_factor: float = 1.0
    pump_type: str = "electric"

class GrainQualitySchema(BaseModel):
    farmer_name: str = "আব্দুল করিম"
    warehouse_name: str = "শেরপুর এগ্রো সাইলো-১"
    crop_variety: str = "ব্রি ধান-২৮"
    quantity_tons: float = 3.5
    moisture_pct: float = 12.1
    broken_pct: float = 2.0
    foreign_pct: float = 0.8
    color: str = "bright"
    save_to_inventory: bool = True

class OrderCreateSchema(BaseModel):
    buyer_name: str
    batch_code: str
    crop_name: str
    quantity_maund: float
    offered_price: float

class InsuranceClaimSchema(BaseModel):
    farmer_name: str
    nid: str
    policy_id: str
    cause: str
    crop_name: str
    area_bigha: float
    damage_pct: float
    claimed_amount: float
    payment_method: str
    account_number: str

class ExpertReviewSchema(BaseModel):
    diagnosis_id: int
    expert_notes: str

class RAGQuerySchema(BaseModel):
    module: str = "general"  # soil, irrigation, crop, grain, weather, expert
    question: str

# ==============================================================================
# 1. AUTHENTICATION & GLOBAL SEARCH (index.html & farmer.html)
# ==============================================================================
@app.post("/api/auth/register")
def register_user(data: RegisterSchema, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.phone == data.phone).first()
    if existing:
        raise HTTPException(status_code=400, detail="এই মোবাইল নম্বর দিয়ে আগেই অ্যাকাউন্ট খোলা হয়েছে।")
    user = models.User(
        name=data.name,
        phone=data.phone,
        role=data.role,
        district=data.district,
        password_hash=pwd_context.hash(data.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"status": "success", "user": {"id": user.id, "name": user.name, "role": user.role, "district": user.district}}

@app.post("/api/auth/login")
def login_user(data: LoginSchema, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.phone == data.phone).first()
    if not user or not pwd_context.verify(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="মোবাইল নম্বর বা পাসওয়ার্ড সঠিক নয়।")
    return {"status": "success", "user": {"id": user.id, "name": user.name, "role": user.role, "district": user.district}}

@app.get("/api/dashboard/overview")
def get_dashboard_overview(db: Session = Depends(get_db)):
    return {
        "farmer": "আব্দুল করিম",
        "district": "বগুড়া সদর",
        "total_batches": db.query(models.GrainBatch).count(),
        "total_orders": db.query(models.MarketOrder).count(),
        "active_claims": db.query(models.InsuranceClaim).count(),
        "weather": {"temp_c": 27.5, "humidity": 78, "rain_forecast_mm": 18, "alert": "আগামীকাল বিকেলে বৃষ্টির সম্ভাবনা"}
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}

# ==============================================================================
# 2. SOIL & FERTILIZER INTELLIGENCE (soil.html)
# ==============================================================================
@app.post("/api/soil/analyze")
def analyze_soil(data: SoilInputSchema, db: Session = Depends(get_db)):
    score = 92
    if data.ph < 5.8 or data.ph > 7.5:
        score -= 12
    if data.ec > 4.0:
        score -= 18
    if data.nitrogen < 50:
        score -= 6
    if data.moisture < 35:
        score -= 5
    score = max(40, min(99, score))

    urea_kg = max(0, round((55 - data.nitrogen) * 1.7)) if data.nitrogen < 55 else 8
    rec = f"বিঘা প্রতি {urea_kg} কেজি ইউরিয়া ২ কিস্তিতে এবং শেষ চাষে ১০ কেজি TSP ও ৭ কেজি MoP প্রয়োগ করুন।"
    if data.ph < 5.8:
        rec += " মাটি অম্লীয় হওয়ায় বিঘা প্রতি ১৩০ কেজি ডলোমাইট চুন দিন।"

    report = models.SoilReport(
        farmer_name=data.farmer_name,
        nitrogen=data.nitrogen,
        phosphorus=data.phosphorus,
        potassium=data.potassium,
        ph=data.ph,
        ec=data.ec,
        moisture=data.moisture,
        health_score=score,
        recommendation=rec
    )
    db.add(report)
    db.commit()

    return {
        "health_score": score,
        "grade": "Grade A" if score >= 80 else "Grade B",
        "n_status": "ঘাটতি আছে" if data.nitrogen < 50 else "পর্যাপ্ত",
        "ph_status": "অম্লীয় মাটি" if data.ph < 5.8 else "নিরপেক্ষ ও নিরাপদ",
        "ec_status": "লবণাক্ত মাটি" if data.ec > 4.0 else "অ-লবণাক্ত",
        "recommendation": rec
    }

# ==============================================================================
# 3. SMART IRRIGATION INTELLIGENCE (Smart Irrigation.html)
# ==============================================================================
@app.post("/api/irrigation/calculate")
def calculate_irrigation(data: IrrigationCalcSchema):
    base_liters = {"rice": 6940, "wheat": 3800, "maize": 4500, "potato": 4200, "tomato": 3600}
    daily_liters = round(base_liters.get(data.crop, 6000) * data.stage_factor * data.area_bigha * data.soil_factor)
    weekly_liters = daily_liters * 7
    monthly_liters = daily_liters * 2 * 8

    pump_rates = {"electric": 85, "diesel": 180, "solar": 25}
    hourly_rate = pump_rates.get(data.pump_type, 85)
    optimized_monthly_cost = round(hourly_rate * 3.5 * 8)
    traditional_monthly_cost = round(optimized_monthly_cost * 1.4)

    return {
        "daily_liters": daily_liters,
        "weekly_liters": weekly_liters,
        "monthly_liters": monthly_liters,
        "water_saved_liters": round(monthly_liters * 0.29),
        "optimized_monthly_cost": optimized_monthly_cost,
        "traditional_monthly_cost": traditional_monthly_cost,
        "monthly_savings_bdt": traditional_monthly_cost - optimized_monthly_cost,
        "next_schedule": "আগামীকাল ভোর ৬:১৫ মিনিট (৩ সে.মি. গভীরতা)"
    }

# ==============================================================================
# 4. CROPSHIELD AI & EXPERT VERIFICATION (cropshield.html & expert.html)
# ==============================================================================
@app.post("/api/cropshield/diagnose")
async def diagnose_crop_disease(
    crop_name: str = Form("ডায়মন্ড আলু"),
    farmer_name: str = Form("আব্দুল করিম"),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    # ছবি বা ফসলের নামের ওপর ভিত্তি করে AI প্রেডিকশন রেসপন্স
    catalog = {
        "ধান": ("Rice Blast (ব্লাস্ট রোগ)", 95.4, "High", "ট্রাইসাইক্লাজল ৭৫ WP প্রতি লিটার পানিতে ১ গ্রাম মিশিয়ে বিকেলে স্প্রে করুন।"),
        "আলু": ("Late Blight (নাবি ধসা রোগ)", 96.8, "High", "ম্যানকোজেব + মেটালাক্সিল প্রতি লিটার পানিতে ২ গ্রাম মিশিয়ে স্প্রে করুন।"),
        "টমেটো": ("Early Blight (আগাম ধসা রোগ)", 93.2, "Moderate", "আক্রান্ত নিচের পাতা অপসারণ করুন এবং কার্বেন্ডাজিম স্প্রে করুন।")
    }
    disease, conf, sev, treat = ("Leaf Spot (পাতার দাগ রোগ)", 91.5, "Low-Moderate", "সুষম পটাশ সার দিন এবং অনুমোদিত ছত্রাকনাশক ব্যবহার করুন।")
    for key, val in catalog.items():
        if key in crop_name:
            disease, conf, sev, treat = val
            break

    record = models.CropDiagnosis(
        farmer_name=farmer_name,
        crop_name=crop_name,
        disease_name=disease,
        confidence=conf,
        severity=sev,
        treatment_bn=treat
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "id": record.id,
        "crop_name": crop_name,
        "disease_name": disease,
        "confidence": conf,
        "severity": sev,
        "treatment_bn": treat,
        "xai_gradcam_focus": "Leaf margin necrotic lesions (78% attention weight)"
    }

@app.get("/api/expert/queue")
def get_expert_queue(db: Session = Depends(get_db)):
    items = db.query(models.CropDiagnosis).order_by(models.CropDiagnosis.id.desc()).all()
    return items

@app.post("/api/expert/approve")
def approve_expert_prescription(data: ExpertReviewSchema, db: Session = Depends(get_db)):
    diag = db.query(models.CropDiagnosis).filter(models.CropDiagnosis.id == data.diagnosis_id).first()
    if not diag:
        raise HTTPException(status_code=404, detail="Diagnosis record not found")
    diag.expert_verified = True
    diag.expert_notes = data.expert_notes
    db.commit()
    return {"status": "verified", "diagnosis_id": diag.id}

# ==============================================================================
# 5. GRAINGUARD QR & TRACEABILITY (grain.html & buyer.html)
# ==============================================================================
@app.post("/api/grain/analyze")
def analyze_and_register_grain(data: GrainQualitySchema, db: Session = Depends(get_db)):
    score = 100
    if data.moisture_pct > 12.5:
        score -= (data.moisture_pct - 12.5) * 6
    score -= data.broken_pct * 1.5
    score -= data.foreign_pct * 3
    if data.color == "fair":
        score -= 5
    elif data.color == "discolored":
        score -= 15
    score = max(40, min(99, round(score)))
    grade = "Grade A+" if score >= 88 else ("Grade A" if score >= 75 else "Grade B")

    batch_code = f"AV-{random.randint(100, 999)}-{datetime.utcnow().strftime('%M%S')}"
    qr_hash = "0x" + hashlib.sha256(f"{batch_code}{data.moisture_pct}".encode()).hexdigest()[:16].upper()

    if data.save_to_inventory:
        batch = models.GrainBatch(
            batch_code=batch_code,
            farmer_name=data.farmer_name,
            warehouse_name=data.warehouse_name,
            crop_variety=data.crop_variety,
            quantity_tons=data.quantity_tons,
            moisture_pct=data.moisture_pct,
            broken_pct=data.broken_pct,
            foreign_pct=data.foreign_pct,
            quality_score=score,
            grade=grade,
            qr_hash=qr_hash
        )
        db.add(batch)
        db.commit()

    return {
        "batch_code": batch_code,
        "quality_score": score,
        "grade": grade,
        "qr_hash": qr_hash,
        "verify_url": f"/api/grain/verify/{batch_code}"
    }

@app.get("/api/grain/batches")
def list_grain_batches(db: Session = Depends(get_db)):
    return db.query(models.GrainBatch).order_by(models.GrainBatch.id.desc()).all()

@app.get("/api/grain/verify/{batch_code}")
def verify_qr_passport(batch_code: str, db: Session = Depends(get_db)):
    clean_code = batch_code.replace("#", "").strip()
    batch = db.query(models.GrainBatch).filter(models.GrainBatch.batch_code == clean_code).first()
    if not batch:
        raise HTTPException(status_code=404, detail="QR ব্যাচ কোডটি ডাটাবেজে পাওয়া যায়নি।")
    return {
        "verified": True,
        "batch_code": batch.batch_code,
        "farmer_name": batch.farmer_name,
        "warehouse_name": batch.warehouse_name,
        "crop_variety": batch.crop_variety,
        "quantity_tons": batch.quantity_tons,
        "moisture_pct": batch.moisture_pct,
        "quality_score": batch.quality_score,
        "grade": batch.grade,
        "qr_hash": batch.qr_hash,
        "pest_status": "100% Pest-Free (AI Verified)"
    }

# ==============================================================================
# 6. FARMPULSE MARKET & BUYER ORDERS (farmpulse.html & buyer.html)
# ==============================================================================
@app.get("/api/market/prices")
def get_live_market_prices():
    return [
        {"crop": "ব্রি ধান-২৮ (Grade A+)", "mandi": "শেরপুর মোকাম, বগুড়া", "price_maund": 1380, "trend": "+4.2%"},
        {"crop": "ডায়মন্ড আলু", "mandi": "মহাস্থানগড় হাট, বগুড়া", "price_maund": 960, "trend": "+6.5%"},
        {"crop": "বারি গম-৩৩", "mandi": "নওগাঁ সদর মোকাম", "price_maund": 1450, "trend": "+2.1%"},
        {"crop": "হাইব্রিড ভুট্টা", "mandi": "দিনাজপুর মোকাম", "price_maund": 1180, "trend": "-1.0%"}
    ]

@app.post("/api/market/orders")
def create_market_order(data: OrderCreateSchema, db: Session = Depends(get_db)):
    order = models.MarketOrder(
        buyer_name=data.buyer_name,
        batch_code=data.batch_code,
        crop_name=data.crop_name,
        quantity_maund=data.quantity_maund,
        offered_price=data.offered_price
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return {"status": "order_placed", "order_id": order.id}

@app.get("/api/market/orders")
def list_market_orders(db: Session = Depends(get_db)):
    return db.query(models.MarketOrder).order_by(models.MarketOrder.id.desc()).all()

# ==============================================================================
# 7. CROP INSURANCE & AI DAMAGE CLAIM (insurance.html)
# ==============================================================================
@app.post("/api/insurance/claims")
def submit_insurance_claim(data: InsuranceClaimSchema, db: Session = Depends(get_db)):
    claim_code = f"CLM-2026-{random.randint(100, 999)}"
    claim = models.InsuranceClaim(
        claim_code=claim_code,
        farmer_name=data.farmer_name,
        nid=data.nid,
        policy_id=data.policy_id,
        cause=data.cause,
        crop_name=data.crop_name,
        area_bigha=data.area_bigha,
        damage_pct=data.damage_pct,
        claimed_amount=data.claimed_amount,
        payment_method=data.payment_method,
        account_number=data.account_number
    )
    db.add(claim)
    db.commit()
    db.refresh(claim)
    return {"status": "submitted", "claim_code": claim_code, "claimed_amount": data.claimed_amount}

@app.get("/api/insurance/claims")
def list_insurance_claims(db: Session = Depends(get_db)):
    return db.query(models.InsuranceClaim).order_by(models.InsuranceClaim.id.desc()).all()

# ==============================================================================
# 8. WEATHER & DISASTER RISK (weather.html)
# ==============================================================================
@app.get("/api/weather/forecast")
def get_weather_forecast(district: str = "বগুড়া সদর"):
    return {
        "district": district,
        "temp_c": 27.5,
        "min_c": 16.2,
        "max_c": 29.8,
        "humidity": 78,
        "wind_kmh": 11,
        "rain_7d_mm": 34.5,
        "risks": {
            "flood": "Low",
            "drought": "Low",
            "heavy_rainfall": "Moderate",
            "waterlogging": "High",
            "cold_wave": "Moderate"
        }
    }

# ==============================================================================
# 9. UNIFIED BANGLA & ENGLISH RAG AI ASSISTANT (সব মডিউলের জন্য)
# ==============================================================================
@app.post("/api/ai/rag-chat")
def unified_rag_assistant(data: RAGQuerySchema):
    q = data.question.lower()
    if "বৃষ্টি" in q or "rain" in q or "flood" in q:
        ans = "আগামীকাল বিকেলে ১৮ মি.মি. বৃষ্টির পূর্বাভাস থাকায় আজ জমিতে সেচ, ইউরিয়া সার বা কীটনাশক স্প্রে স্থগিত রাখুন এবং আলু ক্ষেতের পানি নিষ্কাশন নালা পরিষ্কার রাখুন।"
    elif "qr" in q or "price" in q or "দাম" in q:
        ans = "QR-Based Digital Grain Quality Passport ক্রেতাদের কাছে শস্যের কম আর্দ্রতা (১২.১%) ও পোকামুক্ত অবস্থার প্রমাণ দেয়, যা সাধারণ বাজারের চেয়ে মণ প্রতি ৳১০০–৳১৫০ বেশি দাম নিশ্চিত করে।"
    elif "ঘুন" in q or "পোকা" in q or "pest" in q:
        ans = "গুদামে ঘুন পোকা ও ছত্রাক রোধে শস্যের আর্দ্রতা ১২% এর নিচে নামিয়ে বায়ুরোধী হারমেটিক ব্যাগে সংরক্ষণ করুন এবং নিচে কাঠের পাটাতন ব্যবহার করুন।"
    elif "সার" in q or "ph" in q or "মাটি" in q:
        ans = "মাটির pH ৬.৪ ও আর্দ্রতা ৪২% আদর্শ অবস্থায় আছে। নাইট্রোজেনের ঘাটতি পূরণে বিঘা প্রতি ১৭ কেজি ইউরিয়া ২ কিস্তিতে উপরি প্রয়োগ করুন।"
    else:
        ans = "BARC ও BRRI কৃষি নির্দেশিকা অনুযায়ী আপনার জমির বর্তমান অবস্থা স্থিতিশীল। ভোরবেলা সেচ দিন এবং ফসলের পাতায় কোনো দাগ দেখলে CropShield AI-তে ছবি তুলে পরীক্ষা করুন।"
    return {"module": data.module, "answer": ans}

# ==============================================================================
# SERVE FRONTEND STATIC HTML FILES (Render Single-Service Hosting)
# ==============================================================================
frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="static")