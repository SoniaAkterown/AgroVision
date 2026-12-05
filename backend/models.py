from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    phone = Column(String(30), unique=True, index=True, nullable=False)
    role = Column(String(30), default="farmer")  # farmer, buyer, expert, admin
    district = Column(String(80), default="বগুড়া সদর")
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class FarmPlot(Base):
    __tablename__ = "farm_plots"
    id = Column(Integer, primary_key=True, index=True)
    farmer_name = Column(String(120), default="আব্দুল করিম")
    plot_name = Column(String(120))
    crop_name = Column(String(100))
    area_bigha = Column(Float, default=2.5)
    soil_type = Column(String(80), default="দোআঁশ মাটি")
    moisture_pct = Column(Float, default=42.0)

class SoilReport(Base):
    __tablename__ = "soil_reports"
    id = Column(Integer, primary_key=True, index=True)
    farmer_name = Column(String(120), default="আব্দুল করিম")
    nitrogen = Column(Float)
    phosphorus = Column(Float)
    potassium = Column(Float)
    ph = Column(Float)
    ec = Column(Float)
    moisture = Column(Float)
    health_score = Column(Integer)
    recommendation = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class CropDiagnosis(Base):
    __tablename__ = "crop_diagnoses"
    id = Column(Integer, primary_key=True, index=True)
    farmer_name = Column(String(120), default="আব্দুল করিম")
    crop_name = Column(String(100))
    disease_name = Column(String(150))
    confidence = Column(Float)
    severity = Column(String(50))
    treatment_bn = Column(Text)
    expert_verified = Column(Boolean, default=False)
    expert_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class GrainBatch(Base):
    __tablename__ = "grain_batches"
    id = Column(Integer, primary_key=True, index=True)
    batch_code = Column(String(50), unique=True, index=True)
    farmer_name = Column(String(120), default="আব্দুল করিম")
    warehouse_name = Column(String(120), default="শেরপুর এগ্রো সাইলো-১")
    crop_variety = Column(String(100))
    quantity_tons = Column(Float)
    moisture_pct = Column(Float)
    broken_pct = Column(Float, default=2.0)
    foreign_pct = Column(Float, default=0.8)
    quality_score = Column(Integer)
    grade = Column(String(20))
    price_per_maund = Column(Float, default=1380.0)
    qr_hash = Column(String(120))
    created_at = Column(DateTime, default=datetime.utcnow)

class MarketOrder(Base):
    __tablename__ = "market_orders"
    id = Column(Integer, primary_key=True, index=True)
    buyer_name = Column(String(120))
    batch_code = Column(String(50))
    crop_name = Column(String(100))
    quantity_maund = Column(Float)
    offered_price = Column(Float)
    status = Column(String(40), default="Pending")
    created_at = Column(DateTime, default=datetime.utcnow)

class InsuranceClaim(Base):
    __tablename__ = "insurance_claims"
    id = Column(Integer, primary_key=True, index=True)
    claim_code = Column(String(50), unique=True, index=True)
    farmer_name = Column(String(120))
    nid = Column(String(40))
    policy_id = Column(String(60))
    cause = Column(String(100))
    crop_name = Column(String(100))
    area_bigha = Column(Float)
    damage_pct = Column(Float)
    claimed_amount = Column(Float)
    payment_method = Column(String(80))
    account_number = Column(String(40))
    status = Column(String(50), default="Under Review")
    created_at = Column(DateTime, default=datetime.utcnow)