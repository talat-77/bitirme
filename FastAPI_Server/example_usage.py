"""
FastAPI ile Alzheimer API Kullanım Örnekleri
"""

import requests
import json
from typing import List
import time

# API Base URL
BASE_URL = "http://localhost:8000"

# ============================================
# 1. SAĞLIK KONTROLÜ
# ============================================
def check_health():
    """API'nin sağlık durumunu kontrol et"""
    print("=" * 60)
    print("1. SAĞLIK KONTROLÜ")
    print("=" * 60)
    
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception as e:
        print(f"Hata: {str(e)}")
    print()


# ============================================
# 2. API HAKKINDA BİLGİ
# ============================================
def get_api_info():
    """API hakkında detaylı bilgi al"""
    print("=" * 60)
    print("2. API BİLGİSİ")
    print("=" * 60)
    
    try:
        response = requests.get(f"{BASE_URL}/api-info")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception as e:
        print(f"Hata: {str(e)}")
    print()


# ============================================
# 3. TEK HASTA TAHMINI
# ============================================
def predict_single_patient():
    """Tek bir hasta için Alzheimer tahmini yap"""
    print("=" * 60)
    print("3. TEK HASTA TAHMINI")
    print("=" * 60)
    
    # Örnek hasta verisi
    patient_data = {
        "age": 75,
        "sex": 1,
        "ethnicity": 0,
        "education_level": 2,
        "bmi": 26.5,
        "smoking": 0,
        "alcohol_consumption": 2.0,
        "physical_activity": 3.0,
        "diet_quality": 7.0,
        "sleep_quality": 6.0,
        "family_history_alzheimers": 1,
        "cardiovascular_disease": 0,
        "diabetes": 0,
        "depression": 1,
        "head_injury": 0,
        "hypertension": 1,
        "systolic_bp": 140,
        "diastolic_bp": 90,
        "total_cholesterol": 210,
        "ldl_cholesterol": 130,
        "hdl_cholesterol": 45,
        "triglycerides": 150,
        "mmse_score": 22,
        "functional_assessment_score": 7,
        "memory_complaints": 1,
        "behavioral_problems": 0,
        "adl_score": 8,
        "confusion": 0,
        "disorientation": 0,
        "personality_changes": 0,
        "difficulty_completing_tasks": 1,
        "forgetfulness": 1
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/predict",
            json=patient_data
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"Status Code: {response.status_code}")
            print(f"\n✅ TAHMIN BAŞARILI")
            print(f"Tahmin: {result['prediction']} - {'Alzheimer Hastalığı' if result['prediction'] == 1 else 'Sağlıklı'}")
            print(f"Güven Skoru: {result['confidence']:.2%}")
            print(f"Risk Seviyesi: {result['risk_level']}")
            print(f"\nDetaylı Bilgiler:")
            print(f"  - Alzheimer Olasılığı: {result['details']['alzheimer_probability']:.2%}")
            print(f"  - Sağlıklı Olasılığı: {result['details']['healthy_probability']:.2%}")
            print(f"  - Yaş Grubu: {result['details']['age_group']}")
            print(f"  - BMI Kategorisi: {result['details']['bmi_category']}")
            print(f"  - Risk Faktörleri Sayısı: {result['details']['risk_factors']['total_risk_factors']}")
        else:
            print(f"Hata: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"Hata: {str(e)}")
    print()


# ============================================
# 4. SAĞLIKLI HASTA TAHMINI
# ============================================
def predict_healthy_patient():
    """Düşük risk profili olan hasta tahmini"""
    print("=" * 60)
    print("4. SAĞLIKLI HASTA TAHMINI (Düşük Risk)")
    print("=" * 60)
    
    patient_data = {
        "age": 65,
        "sex": 0,
        "ethnicity": 0,
        "education_level": 3,
        "bmi": 24.0,
        "smoking": 0,
        "alcohol_consumption": 1.0,
        "physical_activity": 5.0,
        "diet_quality": 9.0,
        "sleep_quality": 8.0,
        "family_history_alzheimers": 0,
        "cardiovascular_disease": 0,
        "diabetes": 0,
        "depression": 0,
        "head_injury": 0,
        "hypertension": 0,
        "systolic_bp": 120,
        "diastolic_bp": 80,
        "total_cholesterol": 180,
        "ldl_cholesterol": 100,
        "hdl_cholesterol": 60,
        "triglycerides": 100,
        "mmse_score": 28,
        "functional_assessment_score": 10,
        "memory_complaints": 0,
        "behavioral_problems": 0,
        "adl_score": 10,
        "confusion": 0,
        "disorientation": 0,
        "personality_changes": 0,
        "difficulty_completing_tasks": 0,
        "forgetfulness": 0
    }
    
    try:
        response = requests.post(f"{BASE_URL}/predict", json=patient_data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ TAHMIN BAŞARILI")
            print(f"Tahmin: {'Sağlıklı' if result['prediction'] == 0 else 'Alzheimer'}")
            print(f"Güven Skoru: {result['confidence']:.2%}")
            print(f"Risk Seviyesi: {result['risk_level']}")
        else:
            print(f"Hata: {response.status_code}")
            
    except Exception as e:
        print(f"Hata: {str(e)}")
    print()


# ============================================
# 5. TOPLU HASTA TAHMINI
# ============================================
def predict_batch_patients():
    """Birden fazla hasta için toplu tahmin"""
    print("=" * 60)
    print("5. TOPLU HASTA TAHMINI")
    print("=" * 60)
    
    patients = [
        {
            "age": 75,
            "sex": 1,
            "ethnicity": 0,
            "education_level": 2,
            "bmi": 26.5,
            "smoking": 0,
            "alcohol_consumption": 2.0,
            "physical_activity": 3.0,
            "diet_quality": 7.0,
            "sleep_quality": 6.0,
            "family_history_alzheimers": 1,
            "cardiovascular_disease": 0,
            "diabetes": 0,
            "depression": 1,
            "head_injury": 0,
            "hypertension": 1,
            "systolic_bp": 140,
            "diastolic_bp": 90,
            "total_cholesterol": 210,
            "ldl_cholesterol": 130,
            "hdl_cholesterol": 45,
            "triglycerides": 150,
            "mmse_score": 22,
            "functional_assessment_score": 7,
            "memory_complaints": 1,
            "behavioral_problems": 0,
            "adl_score": 8,
            "confusion": 0,
            "disorientation": 0,
            "personality_changes": 0,
            "difficulty_completing_tasks": 1,
            "forgetfulness": 1
        },
        {
            "age": 65,
            "sex": 0,
            "ethnicity": 0,
            "education_level": 3,
            "bmi": 24.0,
            "smoking": 0,
            "alcohol_consumption": 1.0,
            "physical_activity": 5.0,
            "diet_quality": 9.0,
            "sleep_quality": 8.0,
            "family_history_alzheimers": 0,
            "cardiovascular_disease": 0,
            "diabetes": 0,
            "depression": 0,
            "head_injury": 0,
            "hypertension": 0,
            "systolic_bp": 120,
            "diastolic_bp": 80,
            "total_cholesterol": 180,
            "ldl_cholesterol": 100,
            "hdl_cholesterol": 60,
            "triglycerides": 100,
            "mmse_score": 28,
            "functional_assessment_score": 10,
            "memory_complaints": 0,
            "behavioral_problems": 0,
            "adl_score": 10,
            "confusion": 0,
            "disorientation": 0,
            "personality_changes": 0,
            "difficulty_completing_tasks": 0,
            "forgetfulness": 0
        }
    ]
    
    try:
        response = requests.post(f"{BASE_URL}/batch-predict", json=patients)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ TOPLU TAHMIN BAŞARILI")
            print(f"Toplam Tahmin Sayısı: {result['total_predictions']}")
            print("\nTahminler:")
            for i, pred in enumerate(result['predictions'], 1):
                prediction_text = 'Alzheimer' if pred['prediction'] == 1 else 'Sağlıklı'
                print(f"  {i}. Hasta: {prediction_text} (Güven: {pred['confidence']:.2%}, Risk: {pred['risk_level']})")
        else:
            print(f"Hata: {response.status_code}")
            
    except Exception as e:
        print(f"Hata: {str(e)}")
    print()


# ============================================
# 6. ÖZELLİKLER
# ============================================
def get_features():
    """API'nin beklediği özellikler listesini al"""
    print("=" * 60)
    print("6. API ÖZELLİKLERİ")
    print("=" * 60)
    
    try:
        response = requests.get(f"{BASE_URL}/features")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Toplam Özellik Sayısı: {result.get('count', 0)}")
            print("\nÖzellikler:")
            if 'features' in result:
                for i, feature in enumerate(result['features'], 1):
                    print(f"  {i}. {feature}")
        else:
            print(f"Hata: {response.status_code}")
            
    except Exception as e:
        print(f"Hata: {str(e)}")
    print()


# ============================================
# MAIN FUNCTION
# ============================================
def main():
    """Tüm örnekleri çalıştır"""
    print("\n")
    print("🏥 ALZHEIMER HASTALIĞI TAHMIN API'Sİ - KULLANIM ÖRNEKLERİ")
    print("=" * 60)
    print(f"API URL: {BASE_URL}")
    print("=" * 60)
    
    try:
        # Sağlık kontrolü
        check_health()
        
        # API bilgisi
        get_api_info()
        
        # Özellikler
        get_features()
        
        # Tek hasta tahmini
        predict_single_patient()
        
        # Sağlıklı hasta tahmini
        predict_healthy_patient()
        
        # Toplu tahmin
        predict_batch_patients()
        
        print("\n✅ TÜM TESTLER TAMAMLANDI")
        
    except requests.exceptions.ConnectionError:
        print("❌ HATA: API sunucusuna bağlanılamadı.")
        print(f"Lütfen FastAPI sunucusunun {BASE_URL} adresinde çalıştığından emin olun.")
        print("\nSunucuyu başlatmak için:\n  python main.py")


if __name__ == "__main__":
    main()
