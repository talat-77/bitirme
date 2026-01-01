"""
Alzheimer Hastalığı Tahmin API'si - FastAPI
Bu API, eğitilmiş makine öğrenmesi modeli kullanarak Alzheimer hastalığı tahmini yapabilir.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List
import numpy as np
import pandas as pd
import joblib
import os
from sklearn.preprocessing import StandardScaler
import warnings

warnings.filterwarnings('ignore')

# FastAPI uygulamasını başlat
app = FastAPI(
    title="Alzheimer Hastalığı Tahmin API'si",
    description="Alzheimer hastalığını tahmin etmek için makine öğrenmesi modelini kullanan API",
    version="1.0.0"
)

# CORS middleware'ini ekle (ASP.NET Core uygulaması için)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Geliştirme için * kullanabilirsiniz, üretim için belirli domainler belirtin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global değişkenler
model = None
scaler = None
feature_names = None


class PatientData(BaseModel):
    """Hasta verileri için Pydantic modeli"""
    age: float = Field(..., ge=0, le=100, description="Yaş (0-100)")
    sex: int = Field(..., ge=0, le=1, description="Cinsiyet (0=Erkek, 1=Kadın)")
    ethnicity: int = Field(..., ge=0, le=3, description="Etnik Köken (0=Beyaz, 1=Afrika, 2=Asya, 3=Diğer)")
    education_level: int = Field(..., ge=0, le=3, description="Eğitim Seviyesi")
    bmi: float = Field(..., ge=10, le=50, description="Vücut Kitle İndeksi")
    smoking: int = Field(..., ge=0, le=1, description="Sigara (0=Hayır, 1=Evet)")
    alcohol_consumption: float = Field(..., ge=0, le=20, description="Alkol Tüketimi")
    physical_activity: float = Field(..., ge=0, le=10, description="Fiziksel Aktivite")
    diet_quality: float = Field(..., ge=0, le=10, description="Diyet Kalitesi")
    sleep_quality: float = Field(..., ge=0, le=10, description="Uyku Kalitesi")
    family_history_alzheimers: int = Field(..., ge=0, le=1, description="Ailede Alzheimer Geçmişi")
    cardiovascular_disease: int = Field(..., ge=0, le=1, description="Kardiyovasküler Hastalık")
    diabetes: int = Field(..., ge=0, le=1, description="Diyabet")
    depression: int = Field(..., ge=0, le=1, description="Depresyon")
    head_injury: int = Field(..., ge=0, le=1, description="Baş Yaralanması")
    hypertension: int = Field(..., ge=0, le=1, description="Hipertansiyon")
    systolic_bp: float = Field(..., ge=80, le=200, description="Sistolik Kan Basıncı")
    diastolic_bp: float = Field(..., ge=50, le=130, description="Diyastolik Kan Basıncı")
    total_cholesterol: float = Field(..., ge=100, le=350, description="Total Kolesterol")
    ldl_cholesterol: float = Field(..., ge=0, le=250, description="LDL Kolesterol")
    hdl_cholesterol: float = Field(..., ge=0, le=150, description="HDL Kolesterol")
    triglycerides: float = Field(..., ge=0, le=500, description="Trigliserid")
    mmse_score: float = Field(..., ge=0, le=30, description="MMSE Skoru (Bilişsel)")
    functional_assessment_score: float = Field(..., ge=0, le=10, description="Fonksiyonel Değerlendirme")
    memory_complaints: int = Field(..., ge=0, le=1, description="Hafıza Şikayetleri")
    behavioral_problems: int = Field(..., ge=0, le=1, description="Davranış Problemleri")
    adl_score: float = Field(..., ge=0, le=10, description="ADL Skoru")
    confusion: int = Field(..., ge=0, le=1, description="Konfüzyon")
    disorientation: int = Field(..., ge=0, le=1, description="Dezoryantasyon")
    personality_changes: int = Field(..., ge=0, le=1, description="Kişilik Değişiklikleri")
    difficulty_completing_tasks: int = Field(..., ge=0, le=1, description="Görev Tamamlama Zorluğu")
    forgetfulness: int = Field(..., ge=0, le=1, description="Unutkanlık")


class PredictionResponse(BaseModel):
    """Tahmin sonucu yanıtı"""
    prediction: int = Field(..., description="Tahmin (0=Sağlıklı, 1=Alzheimer)")
    confidence: float = Field(..., description="Güven Skoru (0-1)")
    risk_level: str = Field(..., description="Risk Seviyesi")
    details: dict = Field(..., description="Detaylı Bilgiler")


class BatchPredictionResponse(BaseModel):
    """Toplu tahmin yanıtı"""
    predictions: List[PredictionResponse]
    total_predictions: int


@app.on_event("startup")
async def startup_event():
    """Uygulama başlatıldığında çalışacak kod"""
    global model, scaler, feature_names
    
    try:
        # Model dosyasının yolunu belirle
        model_path = os.path.join(os.path.dirname(__file__), "models", "best_model.pkl")
        scaler_path = os.path.join(os.path.dirname(__file__), "models", "scaler.pkl")
        features_path = os.path.join(os.path.dirname(__file__), "models", "feature_names.pkl")
        
        # Model ve scaler'ı yükle
        if os.path.exists(model_path):
            model = joblib.load(model_path)
            print("✓ Model başarıyla yüklendi")
        else:
            print("⚠ Model dosyası bulunamadı. Tahminler çalışmayacak.")
            
        if os.path.exists(scaler_path):
            scaler = joblib.load(scaler_path)
            print("✓ Scaler başarıyla yüklendi")
            
        if os.path.exists(features_path):
            feature_names = joblib.load(features_path)
            print("✓ Özellik adları başarıyla yüklendi")
            
    except Exception as e:
        print(f"❌ Model yüklenirken hata: {str(e)}")


@app.get("/", tags=["Bilgi"])
async def root():
    """API ana sayfası"""
    return {
        "message": "Alzheimer Hastalığı Tahmin API'sine hoş geldiniz",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "predict": "/predict",
            "batch_predict": "/batch-predict",
            "docs": "/docs"
        }
    }


@app.get("/health", tags=["Bilgi"])
async def health_check():
    """API sağlık durumu kontrolü"""
    if model is None:
        return {
            "status": "warning",
            "message": "API çalışıyor ancak model yüklenmedi",
            "model_loaded": False
        }
    
    return {
        "status": "healthy",
        "message": "API ve model başarıyla yüklendi",
        "model_loaded": True,
        "features_count": len(feature_names) if feature_names else 0
    }


def calculate_derived_features(data_dict: dict) -> dict:
    """Türetilmiş özellikler hesapla"""
    # Cholesterol Risk
    cholesterol_risk = 0
    if data_dict.get('CholesterolTotal', 0) > 240:
        cholesterol_risk = 1
    
    # BP Risk
    bp_risk = 0
    if data_dict.get('SystolicBP', 0) > 140 or data_dict.get('DiastolicBP', 0) > 90:
        bp_risk = 1
    
    # Cognitive Risk
    cognitive_risk = 0
    if data_dict.get('MMSE', 30) < 24:
        cognitive_risk = 1
    
    # Lifestyle Score
    lifestyle_score = (
        (1 - data_dict.get('Smoking', 0)) * 2 +
        max(0, 10 - data_dict.get('AlcoholConsumption', 0)) * 0.5 +
        data_dict.get('PhysicalActivity', 0) * 0.5 +
        data_dict.get('DietQuality', 0) * 0.3 +
        data_dict.get('SleepQuality', 0) * 0.3
    )
    
    # Total Risk Factors
    total_risk_factors = (
        data_dict.get('FamilyHistoryAlzheimers', 0) +
        data_dict.get('CardiovascularDisease', 0) +
        data_dict.get('Diabetes', 0) +
        data_dict.get('Depression', 0) +
        data_dict.get('HeadInjury', 0) +
        data_dict.get('Hypertension', 0) +
        data_dict.get('MemoryComplaints', 0) +
        data_dict.get('Confusion', 0) +
        data_dict.get('Disorientation', 0) +
        data_dict.get('PersonalityChanges', 0) +
        data_dict.get('DifficultyCompletingTasks', 0) +
        data_dict.get('Forgetfulness', 0)
    )
    
    # Symptom Score
    symptom_score = (
        data_dict.get('MemoryComplaints', 0) * 2 +
        data_dict.get('Confusion', 0) * 2 +
        data_dict.get('Disorientation', 0) * 2 +
        data_dict.get('PersonalityChanges', 0) +
        data_dict.get('BehavioralProblems', 0) +
        data_dict.get('DifficultyCompletingTasks', 0) +
        data_dict.get('Forgetfulness', 0)
    )
    
    # Age Group Encoded
    age = data_dict.get('Age', 0)
    if age < 65:
        age_group = 0
    elif age < 75:
        age_group = 1
    elif age < 85:
        age_group = 2
    else:
        age_group = 3
    
    # BMI Category Encoded
    bmi = data_dict.get('BMI', 0)
    if bmi < 18.5:
        bmi_category = 0
    elif bmi < 25:
        bmi_category = 1
    elif bmi < 30:
        bmi_category = 2
    else:
        bmi_category = 3
    
    return {
        'Cholesterol_Risk': cholesterol_risk,
        'BP_Risk': bp_risk,
        'Cognitive_Risk': cognitive_risk,
        'Lifestyle_Score': lifestyle_score,
        'Total_Risk_Factors': total_risk_factors,
        'Symptom_Score': symptom_score,
        'AgeGroup_Encopied': age_group,
        'BMI_Category_Encoded': bmi_category
    }


def map_feature_names(data_dict: dict) -> dict:
    """
    API'den gelen feature isimlerini model eğitiminde kullanılan isimlerine dönüştür
    """
    feature_mapping = {
        'age': 'Age',
        'sex': 'Gender',
        'ethnicity': 'Ethnicity',
        'education_level': 'EducationLevel',
        'bmi': 'BMI',
        'smoking': 'Smoking',
        'alcohol_consumption': 'AlcoholConsumption',
        'physical_activity': 'PhysicalActivity',
        'diet_quality': 'DietQuality',
        'sleep_quality': 'SleepQuality',
        'family_history_alzheimers': 'FamilyHistoryAlzheimers',
        'cardiovascular_disease': 'CardiovascularDisease',
        'diabetes': 'Diabetes',
        'depression': 'Depression',
        'head_injury': 'HeadInjury',
        'hypertension': 'Hypertension',
        'systolic_bp': 'SystolicBP',
        'diastolic_bp': 'DiastolicBP',
        'total_cholesterol': 'CholesterolTotal',
        'ldl_cholesterol': 'CholesterolLDL',
        'hdl_cholesterol': 'CholesterolHDL',
        'triglycerides': 'CholesterolTriglycerides',
        'mmse_score': 'MMSE',
        'functional_assessment_score': 'FunctionalAssessment',
        'memory_complaints': 'MemoryComplaints',
        'behavioral_problems': 'BehavioralProblems',
        'adl_score': 'ADL',
        'confusion': 'Confusion',
        'disorientation': 'Disorientation',
        'personality_changes': 'PersonalityChanges',
        'difficulty_completing_tasks': 'DifficultyCompletingTasks',
        'forgetfulness': 'Forgetfulness'
    }
    
    mapped_dict = {}
    for key, value in data_dict.items():
        mapped_key = feature_mapping.get(key, key)
        mapped_dict[mapped_key] = value
    
    # Türetilmiş özellikler ekle
    derived_features = calculate_derived_features(mapped_dict)
    mapped_dict.update(derived_features)
    
    return mapped_dict


@app.post("/predict", response_model=PredictionResponse, tags=["Tahmin"])
async def predict(patient_data: PatientData):
    """
    Tek hasta için Alzheimer hastalığı tahmini yapır.
    
    Parametreler:
    - patient_data: Hasta bilgileri (PatientData modeli)
    
    Dönerler:
    - PredictionResponse: Tahmin sonucu ve güven skoru
    """
    
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model yüklenmedi. Tahmin yapılamıyor."
        )
    
    try:
        # Hasta verilerini dictionary'ye çevir
        data_dict = patient_data.dict()
        
        # Feature isimlerini eşle
        mapped_dict = map_feature_names(data_dict)
        
        # DataFrame oluştur
        df = pd.DataFrame([mapped_dict])
        
        # Veriyi standardize et
        if scaler:
            X_scaled = scaler.transform(df)
        else:
            X_scaled = df.values
        
        # Tahmin yap
        prediction = model.predict(X_scaled)[0]
        prediction_proba = model.predict_proba(X_scaled)[0]
        confidence = float(max(prediction_proba))
        
        # Risk seviyesini belirle
        if confidence >= 0.8:
            risk_level = "Yüksek"
        elif confidence >= 0.6:
            risk_level = "Orta"
        else:
            risk_level = "Düşük"
        
        # Detaylı bilgiler
        details = {
            "alzheimer_probability": float(prediction_proba[1]),
            "healthy_probability": float(prediction_proba[0]),
            "age_group": determine_age_group(patient_data.age),
            "bmi_category": determine_bmi_category(patient_data.bmi),
            "risk_factors": calculate_risk_factors(patient_data)
        }
        
        return PredictionResponse(
            prediction=int(prediction),
            confidence=confidence,
            risk_level=risk_level,
            details=details
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Tahmin yapılırken hata oluştu: {str(e)}"
        )


@app.post("/batch-predict", response_model=BatchPredictionResponse, tags=["Tahmin"])
async def batch_predict(patients_data: List[PatientData]):
    """
    Birden fazla hasta için Alzheimer hastalığı tahmini yapır.
    
    Parametreler:
    - patients_data: Hasta bilgileri listesi
    
    Dönerler:
    - BatchPredictionResponse: Tüm tahminler
    """
    
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model yüklenmedi. Tahmin yapılamıyor."
        )
    
    predictions = []
    
    try:
        for patient_data in patients_data:
            data_dict = patient_data.dict()
            
            # Feature isimlerini eşle
            mapped_dict = map_feature_names(data_dict)
            
            df = pd.DataFrame([mapped_dict])
            
            if scaler:
                X_scaled = scaler.transform(df)
            else:
                X_scaled = df.values
            
            prediction = model.predict(X_scaled)[0]
            prediction_proba = model.predict_proba(X_scaled)[0]
            confidence = float(max(prediction_proba))
            
            if confidence >= 0.8:
                risk_level = "Yüksek"
            elif confidence >= 0.6:
                risk_level = "Orta"
            else:
                risk_level = "Düşük"
            
            details = {
                "alzheimer_probability": float(prediction_proba[1]),
                "healthy_probability": float(prediction_proba[0]),
                "age_group": determine_age_group(patient_data.age),
                "bmi_category": determine_bmi_category(patient_data.bmi),
                "risk_factors": calculate_risk_factors(patient_data)
            }
            
            predictions.append(PredictionResponse(
                prediction=int(prediction),
                confidence=confidence,
                risk_level=risk_level,
                details=details
            ))
        
        return BatchPredictionResponse(
            predictions=predictions,
            total_predictions=len(predictions)
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Toplu tahmin yapılırken hata oluştu: {str(e)}"
        )


def determine_age_group(age: float) -> str:
    """Yaş grubunu belirle"""
    if age < 65:
        return "60 yaş altı"
    elif age < 75:
        return "65-74"
    elif age < 85:
        return "75-84"
    else:
        return "85+ yaş"


def determine_bmi_category(bmi: float) -> str:
    """BMI kategorisini belirle"""
    if bmi < 18.5:
        return "Zayıf"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Aşırı Kilo"
    else:
        return "Obez"


def calculate_risk_factors(patient_data: PatientData) -> dict:
    """Risk faktörlerini hesapla"""
    risk_factors = {
        "family_history": patient_data.family_history_alzheimers == 1,
        "cardiovascular_disease": patient_data.cardiovascular_disease == 1,
        "diabetes": patient_data.diabetes == 1,
        "depression": patient_data.depression == 1,
        "head_injury": patient_data.head_injury == 1,
        "hypertension": patient_data.hypertension == 1,
        "memory_complaints": patient_data.memory_complaints == 1,
        "cognitive_decline": patient_data.mmse_score < 24,
        "total_risk_factors": sum([
            patient_data.family_history_alzheimers,
            patient_data.cardiovascular_disease,
            patient_data.diabetes,
            patient_data.depression,
            patient_data.head_injury,
            patient_data.hypertension,
            patient_data.memory_complaints,
            1 if patient_data.mmse_score < 24 else 0
        ])
    }
    return risk_factors


@app.get("/features", tags=["Bilgi"])
async def get_features():
    """API tarafından beklenen özellik listesini döner"""
    if feature_names:
        return {
            "features": feature_names,
            "count": len(feature_names)
        }
    else:
        return {
            "message": "Özellikler yüklenmedi",
            "features": []
        }


@app.get("/api-info", tags=["Bilgi"])
async def api_info():
    """API hakkında detaylı bilgi"""
    return {
        "name": "Alzheimer Hastalığı Tahmin API'si",
        "version": "1.0.0",
        "description": "Makine öğrenmesi kullanarak Alzheimer hastalığı tahmini yapan API",
        "author": "Talat",
        "endpoints": {
            "GET /": "Ana sayfa",
            "GET /health": "Sağlık kontrolü",
            "POST /predict": "Tek hasta tahmini",
            "POST /batch-predict": "Toplu hasta tahmini",
            "GET /features": "Beklenen özellikler",
            "GET /api-info": "API bilgisi"
        },
        "model_info": {
            "type": "Classification (Binary)",
            "output_0": "Sağlıklı (Alzheimer yok)",
            "output_1": "Alzheimer Hastalığı"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
