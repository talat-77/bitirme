# Alzheimer Hastalığı Tahmin API'si

FastAPI kullanarak geliştirilen, Alzheimer hastalığını tahmin eden makine öğrenmesi API'si.

## 📋 Gereklilikler

- Python 3.8+
- pip (Python paket yöneticisi)

## 🚀 Kurulum ve Başlatma

### 1. Gerekli Paketleri Yükle

```bash
pip install -r requirements.txt
```

### 2. Eğitim Verisi Hazırlığı

CSV dosyanızı (`alzheimers_disease_data.csv`) bu dizine yerleştirin.

Dosya şu sütunları içermelidir:
- Patient ID
- Age, Sex, Ethnicity, Education Level
- BMI, Smoking, Alcohol Consumption, Physical Activity
- Diet Quality, Sleep Quality
- Family History, Cardiovascular Disease, Diabetes, Depression
- Head Injury, Hypertension
- Systolic BP, Diastolic BP
- Total Cholesterol, LDL, HDL, Triglycerides
- MMSE Score, Functional Assessment Score
- Memory Complaints, Behavioral Problems, ADL Score
- Confusion, Disorientation, Personality Changes
- Difficulty Completing Tasks, Forgetfulness
- **Diagnosis** (hedef değişken: 0=Sağlıklı, 1=Alzheimer)

### 3. Modeli Eğit ve Kaydet

```bash
python train_model.py
```

Bu işlem şu dosyaları oluşturacak:
- `models/best_model.pkl` - Eğitilmiş model
- `models/scaler.pkl` - Standardizasyon scaler'ı
- `models/feature_names.pkl` - Özellik adları

### 4. API Sunucusunu Başlat

```bash
python main.py
```

veya

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Sunucu başarıyla başladığında şu mesajı göreceksiniz:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

## 📡 API Endpoints

### 1. Ana Sayfa
```
GET /
```
API hakkında genel bilgi döner.

### 2. Sağlık Kontrolü
```
GET /health
```
API ve model durumunu kontrol et.

Örnek Yanıt:
```json
{
  "status": "healthy",
  "message": "API ve model başarıyla yüklendi",
  "model_loaded": true,
  "features_count": 32
}
```

### 3. Tek Hasta Tahmini
```
POST /predict
```

Örnek İstek:
```json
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
}
```

Örnek Yanıt:
```json
{
  "prediction": 1,
  "confidence": 0.85,
  "risk_level": "Yüksek",
  "details": {
    "alzheimer_probability": 0.85,
    "healthy_probability": 0.15,
    "age_group": "75-84",
    "bmi_category": "Aşırı Kilo",
    "risk_factors": {
      "family_history": true,
      "cardiovascular_disease": false,
      "diabetes": false,
      "depression": true,
      "head_injury": false,
      "hypertension": true,
      "memory_complaints": true,
      "cognitive_decline": true,
      "total_risk_factors": 5
    }
  }
}
```

### 4. Toplu Hasta Tahmini
```
POST /batch-predict
```

Örnek İstek (Dizi olarak birden fazla hasta):
```json
[
  {
    "age": 75,
    "sex": 1,
    ...
  },
  {
    "age": 68,
    "sex": 0,
    ...
  }
]
```

### 5. Özellikler
```
GET /features
```

API'nin beklediği özelliklerin listesini döner.

### 6. API Bilgisi
```
GET /api-info
```

API hakkında detaylı bilgi döner.

## 🔌 ASP.NET Core'dan Kullanım

### C# HttpClient ile Çağrı Örneği

```csharp
using System;
using System.Net.Http;
using System.Text;
using System.Text.Json;
using System.Threading.Tasks;

public class AlzheimersApiClient
{
    private readonly HttpClient _httpClient;
    private const string ApiBaseUrl = "http://localhost:8000";

    public AlzheimersApiClient()
    {
        _httpClient = new HttpClient();
    }

    // Tahmin yapmak için
    public async Task<PredictionResult> PredictAsync(PatientData patient)
    {
        var json = JsonSerializer.Serialize(patient);
        var content = new StringContent(json, Encoding.UTF8, "application/json");
        
        var response = await _httpClient.PostAsync(
            $"{ApiBaseUrl}/predict",
            content
        );

        if (response.IsSuccessStatusCode)
        {
            var responseContent = await response.Content.ReadAsStringAsync();
            return JsonSerializer.Deserialize<PredictionResult>(responseContent);
        }

        throw new Exception($"API Error: {response.StatusCode}");
    }

    // Sağlık kontrolü
    public async Task<HealthCheck> HealthCheckAsync()
    {
        var response = await _httpClient.GetAsync($"{ApiBaseUrl}/health");
        var content = await response.Content.ReadAsStringAsync();
        return JsonSerializer.Deserialize<HealthCheck>(content);
    }
}

public class PatientData
{
    public float Age { get; set; }
    public int Sex { get; set; }
    public int Ethnicity { get; set; }
    public int EducationLevel { get; set; }
    public float Bmi { get; set; }
    public int Smoking { get; set; }
    public float AlcoholConsumption { get; set; }
    public float PhysicalActivity { get; set; }
    public float DietQuality { get; set; }
    public float SleepQuality { get; set; }
    public int FamilyHistoryAlzheimers { get; set; }
    public int CardiovascularDisease { get; set; }
    public int Diabetes { get; set; }
    public int Depression { get; set; }
    public int HeadInjury { get; set; }
    public int Hypertension { get; set; }
    public float SystolicBp { get; set; }
    public float DiastolicBp { get; set; }
    public float TotalCholesterol { get; set; }
    public float LdlCholesterol { get; set; }
    public float HdlCholesterol { get; set; }
    public float Triglycerides { get; set; }
    public float MmseScore { get; set; }
    public float FunctionalAssessmentScore { get; set; }
    public int MemoryComplaints { get; set; }
    public int BehavioralProblems { get; set; }
    public float AdlScore { get; set; }
    public int Confusion { get; set; }
    public int Disorientation { get; set; }
    public int PersonalityChanges { get; set; }
    public int DifficultyCompletingTasks { get; set; }
    public int Forgetfulness { get; set; }
}

public class PredictionResult
{
    public int Prediction { get; set; }
    public float Confidence { get; set; }
    public string RiskLevel { get; set; }
    public Dictionary<string, object> Details { get; set; }
}

public class HealthCheck
{
    public string Status { get; set; }
    public string Message { get; set; }
    public bool ModelLoaded { get; set; }
}
```

## 📚 API Dokümantasyonu

API başlatıldığında Swagger UI ile etkileşimli dokümantasyon kullanabilirsiniz:

```
http://localhost:8000/docs
```

ReDoc alternatif dokümantasyon:
```
http://localhost:8000/redoc
```

## 🐍 Jupyter Notebook Entegrasyonu

Eğer modeli doğrudan Jupyter notebook'tan test etmek istiyorsanız:

```python
import requests
import json

BASE_URL = "http://localhost:8000"

# Sağlık kontrolü
response = requests.get(f"{BASE_URL}/health")
print(response.json())

# Tahmin yapma
patient_data = {
    "age": 75,
    "sex": 1,
    # ... diğer parametreler
}

response = requests.post(
    f"{BASE_URL}/predict",
    json=patient_data
)

print(json.dumps(response.json(), indent=2))
```

## 🛠 Sorun Giderme

### Model yüklenmiyorsa
1. `models/` dizininin var olduğundan emin olun
2. `train_model.py`'ı çalıştırın ve modelin başarıyla eğitildiğini kontrol edin
3. Model dosyaları doğru yolda mı diye kontrol edin

### CORS Hatası
API'ye farklı bir domain'den erişiyorsanız, CORS ayarları otomatik olarak ayarlanmıştır. 
Üretim ortamında `allow_origins` listesini güncelleyin.

### Port 8000 kullanımda ise
```bash
uvicorn main:app --host 0.0.0.0 --port 8001
```

## 📝 Lisans

Bu proje eğitim amaçlı hazırlanmıştır.

## 👨‍💻 İletişim

Sorularınız için lütfen iletişime geçiniz.
