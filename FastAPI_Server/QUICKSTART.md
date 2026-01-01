# 🚀 FastAPI Alzheimer API - 5 Dakika Quick Start

## Hızlı Başlama (5 Adım)

### Adım 1: Dosyaları Hazırla
```bash
# Bu klasörde olduğunuzdan emin olun
cd FastAPI_Server

# Veri setini yerleştirin
# alzheimers_disease_data.csv dosyasını bu klasöre kopyalayın
```

### Adım 2: Paketleri Yükle (2 dakika)
```bash
pip install -r requirements.txt
```

### Adım 3: Modeli Eğit (2 dakika)
```bash
python train_model.py
```

Beklenen çıktı:
```
================================================================================
MODEL EĞİTİMİ TAMAMLANDI
================================================================================
Accuracy:  0.95
Precision: 0.93
Recall:    0.94
F1-Score:  0.93
ROC-AUC:   0.98
```

### Adım 4: API'yi Başlat
```bash
python main.py
```

Gördüğünüz mesaj:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### Adım 5: API'yi Test Et

**Tarayıcı ile:**
```
http://localhost:8000/docs
```

**Python ile (yeni terminal):**
```bash
python example_usage.py
```

**cURL ile:**
```bash
curl http://localhost:8000/health
```

---

## 📊 Bir Tahmin Örneği

### İstek (JSON)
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

### Yanıt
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
      "total_risk_factors": 5
    }
  }
}
```

---

## 🔌 ASP.NET Core'dan Kullanma

### 1. AlzheimersApiClient.cs'yi Kopyala
ASP.NET Core projenize `AlzheimersApiClient.cs` dosyasını kopyalayın.

### 2. Startup.cs'e Ekle
```csharp
// Startup.cs
public void ConfigureServices(IServiceCollection services)
{
    services.AddHttpClient<AlzheimersApiService>();
    services.AddControllers();
}
```

### 3. Controller'da Kullan
```csharp
[ApiController]
[Route("api/[controller]")]
public class PredictionController : ControllerBase
{
    private readonly AlzheimersApiService _apiService;
    
    public PredictionController(AlzheimersApiService apiService)
    {
        _apiService = apiService;
    }
    
    [HttpPost("predict")]
    public async Task<IActionResult> Predict(PatientDataRequest data)
    {
        var result = await _apiService.PredictAsync(data);
        return Ok(result);
    }
}
```

---

## 📚 Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `main.py` | FastAPI sunucusu |
| `train_model.py` | Model eğitim scripti |
| `example_usage.py` | Python kullanım örnekleri |
| `AlzheimersApiClient.cs` | C# istemci kütüphanesi |
| `requirements.txt` | Python bağımlılıkları |
| `README.md` | Detaylı dokümantasyon |
| `DEPLOYMENT.md` | Üretim dağıtım rehberi |

---

## ⚡ Faydalı Linkler

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health
- **API Info**: http://localhost:8000/api-info

---

## 🆘 Sorun Mu?

### "Module not found"
```bash
pip install -r requirements.txt
```

### "Model yüklenmedi"
```bash
python train_model.py
```

### "Port zaten kullanımda"
```bash
uvicorn main:app --port 8001
```

---

## ✅ Sonraki Adımlar

1. ✔️ API'yi başlattı
2. ✔️ Swagger UI'da test etti
3. ✔️ Example kodları çalıştırdı
4. ✔️ ASP.NET Core'a entegre etti
5. ✔️ Üretim ortamında dağıttı (DEPLOYMENT.md)

---

**Hazırlayan**: Talat  
**Versiyon**: 1.0.0  
**Tarih**: 2025
