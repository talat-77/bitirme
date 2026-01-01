# FastAPI Alzheimer Tahmin API - Proje Özeti

## 📁 Proje Yapısı

```
FastAPI_Server/
├── main.py                      # FastAPI uygulaması ana dosyası
├── train_model.py               # Model eğitimi ve kaydetme scripti
├── example_usage.py             # Python'dan API kullanım örnekleri
├── setup.py                     # Kurulum scripti
├── requirements.txt             # Python paket bağımlılıkları
├── AlzheimersApiClient.cs       # C# istemci kütüphanesi
├── ASP.NET_Example.cs           # ASP.NET Core entegrasyon örneği
├── README.md                    # Detaylı dokümantasyon
├── models/                      # Eğitilmiş modeller (otomatik oluşturulur)
│   ├── best_model.pkl           # Eğitilmiş makine öğrenmesi modeli
│   ├── scaler.pkl               # Veri standardizasyon scaler'ı
│   └── feature_names.pkl        # Özellik adları
└── alzheimers_disease_data.csv  # Eğitim veri seti (manuel yerleştirilir)
```

## 🚀 Hızlı Başlangıç

### 1. Kurulum
```bash
# Windows'ta:
python setup.py

# veya manuel olarak:
pip install -r requirements.txt
python train_model.py
python main.py
```

### 2. API Kullanma
- **Swagger Doc**: http://localhost:8000/docs
- **API Base**: http://localhost:8000

### 3. ASP.NET Core'dan Çağrı
C# kodunuzu ASP.NET Core projenize kopyalayın ve DI konteynerine ekleyin.

## 📊 Sunulan Özellikler

### Tahmin Endpointleri
- `POST /predict` - Tek hasta tahmini
- `POST /batch-predict` - Toplu hasta tahmini

### Bilgi Endpointleri
- `GET /health` - Sağlık kontrolü
- `GET /features` - Beklenen özellikleri listele
- `GET /api-info` - API hakkında bilgi

### İstatistik Özellikler
- Risk faktörü analizi
- Yaş grubu kategorisini
- BMI kategorisini
- Alzheimer olasılığı yüzdesi

## 🔧 Teknik Özellikler

### Backend (Python)
- **Framework**: FastAPI 0.104+
- **Server**: Uvicorn
- **ML Framework**: scikit-learn
- **Data Processing**: pandas, numpy
- **Serialization**: joblib

### Frontend (ASP.NET Core)
- HttpClient kullanarak API tükeme
- Async/await pattern
- JSON serialization

## 📝 Veri Formatı

32 hasta özelliği gerekldir:
1. Demografik: Yaş, Cinsiyet, Etnik köken, Eğitim
2. Sağlık: BMI, Sigara, Alkol, Aktivite
3. Beslenme: Diyet kalitesi, Uyku kalitesi
4. Tıbbi Geçmiş: 11 hastalık faktörü
5. Biyokimyasal: Kan basıncı, Kolesterol, Trigliserid
6. Bilişsel: MMSE, Fonksiyonel değerlendirme
7. Semptomlar: 8 semptom göstergesi

## 🎯 Model Performansı

Random Forest Classifier kullanılmaktadır:
- **Eğitim seti**: %80
- **Test seti**: %20
- **Öz öğrenme**: Hayır (stratified split)

Metrikler:
- Accuracy, Precision, Recall
- F1-Score, ROC-AUC
- Confusion Matrix analizi

## 💡 Özellikler

✅ CORS desteği
✅ Detaylı hata mesajları
✅ Async işlemler
✅ Swagger/ReDoc dokümantasyonu
✅ Batch tahmin desteği
✅ Risk analizi
✅ Kullanım örnekleri

## 🔐 Güvenlik Notları

Üretim ortamında:
1. CORS `allow_origins`'ı sınırlandırın
2. API anahtarı ekleyin
3. SSL/TLS kullanın
4. Rate limiting yapılandırın
5. Logging ve monitoring ayarlayın

## 📞 Destek

API hakkında sorular için README.md dosyasını inceleyin.

---

**Oluşturan**: Talat  
**Versiyon**: 1.0.0  
**Tarih**: 2025  
