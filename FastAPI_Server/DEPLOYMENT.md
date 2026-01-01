# FastAPI Alzheimer API - Üretim Deployment Kılavuzu

## 🚀 Üretim Ortamına Dağıtım

### 1. Windows Server Üzerinde Deployment

#### 1.1 Python Kurulumu
```batch
# Python 3.10+ indir ve kur
# https://www.python.org/downloads/

# PATH'e Python eklendiğini doğrula
python --version
```

#### 1.2 Proje Dosyalarını Kopyala
```batch
xcopy C:\YaklasikYol\FastAPI_Server C:\Production\AlzheimersAPI /E /I
cd C:\Production\AlzheimersAPI
```

#### 1.3 Sanal Ortam Oluştur
```batch
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

#### 1.4 Modeli Eğit ve Kur
```batch
# CSV dosyasını bağlı dizine yerleştir
copy C:\DataPath\alzheimers_disease_data.csv .

# Modeli eğit
python train_model.py
```

#### 1.5 Windows Service Olarak Kaydet

**Seçenek A: NSSM kullanarak**

```batch
# NSSM'i indir: https://nssm.cc/download
# C:\nssm-2.24\win64\ dizinine yerleştir

C:\nssm-2.24\win64\nssm.exe install AlzheimersAPI ^
    C:\Production\AlzheimersAPI\venv\Scripts\uvicorn.exe ^
    main:app --host 0.0.0.0 --port 8000

# Servisi başlat
net start AlzheimersAPI

# Servisi durdur
net stop AlzheimersAPI
```

**Seçenek B: Batch Script ile**

```batch
REM start_service.bat
@echo off
cd /d "C:\Production\AlzheimersAPI"
call venv\Scripts\activate.bat
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 2. Linux/Ubuntu Üzerinde Deployment

#### 2.1 Sistem Paketlerini Yükle
```bash
sudo apt-get update
sudo apt-get install python3.10 python3-pip python3-venv
```

#### 2.2 Proje Dosyalarını Kopyala
```bash
sudo mkdir -p /opt/alzheimers-api
sudo cp -r FastAPI_Server/* /opt/alzheimers-api/
cd /opt/alzheimers-api
```

#### 2.3 Sanal Ortam Oluş
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

#### 2.4 Modeli Eğit
```bash
# CSV dosyasını kopyala
cp /path/to/alzheimers_disease_data.csv .

# Modeli eğit
python train_model.py
```

#### 2.5 Systemd Service Oluştur
```bash
sudo nano /etc/systemd/system/alzheimers-api.service
```

İçeriği:
```ini
[Unit]
Description=Alzheimer API Service
After=network.target

[Service]
User=www-data
WorkingDirectory=/opt/alzheimers-api
ExecStart=/opt/alzheimers-api/venv/bin/uvicorn main:app \
    --host 0.0.0.0 --port 8000 --workers 4
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Servisi etkinleştir:
```bash
sudo systemctl daemon-reload
sudo systemctl enable alzheimers-api
sudo systemctl start alzheimers-api
sudo systemctl status alzheimers-api
```

### 3. Docker ile Deployment

#### 3.1 Dockerfile Oluştur
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Sistem bağımlılıkları
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Python bağımlılıkları
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Uygulama dosyaları
COPY . .

# Model dosyaları (varsa)
COPY models/ models/

# Port
EXPOSE 8000

# Başlat
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 3.2 Docker Image Oluştur
```bash
docker build -t alzheimers-api:latest .
```

#### 3.3 Container'ı Çalıştır
```bash
docker run -d \
    --name alzheimers-api \
    -p 8000:8000 \
    -v $(pwd)/models:/app/models \
    alzheimers-api:latest
```

### 4. Nginx Reverse Proxy Konfigürasyonu

```nginx
upstream alzheimers_backend {
    server localhost:8000;
}

server {
    listen 80;
    server_name api.yourdomaine.com;

    # HTTP'yi HTTPS'ye yönlendir
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name api.yourdomain.com;

    ssl_certificate /path/to/certificate.crt;
    ssl_certificate_key /path/to/private.key;

    # SSL ayarları
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    # Gzip sıkıştırma
    gzip on;
    gzip_types application/json;

    # Rate limiting
    limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
    limit_req zone=api_limit burst=20 nodelay;

    location / {
        proxy_pass http://alzheimers_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket desteği
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        
        # Timeout ayarları
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # Swagger UI
    location /docs {
        proxy_pass http://alzheimers_backend/docs;
    }

    location /redoc {
        proxy_pass http://alzheimers_backend/redoc;
    }

    # openapi.json
    location /openapi.json {
        proxy_pass http://alzheimers_backend/openapi.json;
    }
}
```

### 5. Güvenlik Ayarları

#### 5.1 main.py'da CORS Güncellemeleri
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Belirli domain
    allow_credentials=True,
    allow_methods=["POST", "GET"],  # Sadece gerekli metodlar
    allow_headers=["Content-Type"],
)
```

#### 5.2 API Key Ekle (Opsiyonel)
```python
from fastapi import Header, HTTPException

async def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != os.getenv("API_KEY"):
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return x_api_key

@app.post("/predict")
async def predict(patient_data: PatientData, api_key: str = Depends(verify_api_key)):
    # ...
```

### 6. Monitoring ve Logging

#### 6.1 Uvicorn Logging
```bash
uvicorn main:app --log-level debug --access-log
```

#### 6.2 Prometheus Metrics (Opsiyonel)
```bash
pip install prometheus-client prometheus-starlette
```

```python
from prometheus_client import Counter, Histogram, generate_latest
from prometheus_starlette_middleware import PrometheusMiddleware

app.add_middleware(PrometheusMiddleware)

@app.get("/metrics")
async def metrics():
    return generate_latest()
```

### 7. Backup ve Disaster Recovery

```bash
# Günlük backup script
#!/bin/bash
BACKUP_DIR="/backup/alzheimers-api"
mkdir -p $BACKUP_DIR
cp -r /opt/alzheimers-api/models $BACKUP_DIR/models-$(date +%Y%m%d)
```

## ✅ Kontrol Listesi

- [ ] Python ve paketler kuruldu
- [ ] CSV dosyası hazırlandı
- [ ] Model başarıyla eğitildi
- [ ] API sunucusu çalışıyor
- [ ] CORS ayarları güncellendir
- [ ] SSL/TLS sertifikası kuruldu
- [ ] Firewall kuralları ayarlandı
- [ ] Logging etkinleştirildi
- [ ] Backup planı oluşturuldu
- [ ] Monitoring ayarlandı
- [ ] Documentin gözden geçirildi

## 🆘 Troubleshooting

**Sunucu Port 8000'de dinlemiyor**
```bash
# Port numarası değiştir
uvicorn main:app --port 8001
```

**Model dosyaları bulunamıyor**
```bash
# Modeli yeniden eğit
python train_model.py
```

**Yüksek CPU kullanımı**
```bash
# Worker sayısını artır
uvicorn main:app --workers 4
```

**Memory leak**
```bash
# Uvicorn'u otomatik restart edecek şekilde ayarla
systemctl restart alzheimers-api
```

---

**Versiyon**: 1.0.0  
**Son Güncelleme**: 2025
