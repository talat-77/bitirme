"""
FastAPI Alzheimer Tahmin API - Kurulum Betiği
Bu script, gerekli paketleri yükler ve API'yi başlatır.
"""

import os
import sys
import subprocess

def install_requirements():
    """Gerekli paketleri yükle"""
    print("=" * 80)
    print("ADIM 1: GEREKLI PAKETLER YÜKLENIYOR")
    print("=" * 80)
    
    requirements_file = "requirements.txt"
    
    if not os.path.exists(requirements_file):
        print(f"❌ Hata: {requirements_file} dosyası bulunamadı!")
        return False
    
    try:
        print(f"Paketler yükleniyor ({requirements_file} dosyasından)...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_file])
        print("✓ Paketler başarıyla yüklendi\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Paketler yüklenirken hata oluştu: {e}\n")
        return False


def check_csv_file():
    """CSV dosyasının varlığını kontrol et"""
    print("=" * 80)
    print("ADIM 2: EĞITIM VERİSİ KONTROLÜ")
    print("=" * 80)
    
    csv_file = "alzheimers_disease_data.csv"
    
    if os.path.exists(csv_file):
        print(f"✓ CSV dosyası bulundu: {csv_file}\n")
        return True
    else:
        print(f"⚠ UYARI: {csv_file} dosyası bulunamadı!")
        print("  Lütfen CSV dosyasını bu dizine yerleştirin.")
        print("  Model eğitimi için CSV dosyası gereklidir.\n")
        return False


def train_model():
    """Modeli eğit"""
    print("=" * 80)
    print("ADIM 3: MODEL EĞİTİMİ")
    print("=" * 80)
    
    if not os.path.exists("alzheimers_disease_data.csv"):
        print("❌ Model eğitimi yapılamıyor: CSV dosyası bulunamadı!")
        print("   CSV dosyasını yükledikten sonra tekrar deneyin.\n")
        return False
    
    try:
        print("Model eğitiliyor (bu biraz zaman alabilir)...")
        result = subprocess.run(
            [sys.executable, "train_model.py"],
            capture_output=False,
            text=True
        )
        
        if result.returncode == 0:
            print("\n✓ Model başarıyla eğitildi\n")
            return True
        else:
            print("\n❌ Model eğitimi sırasında hata oluştu\n")
            return False
            
    except Exception as e:
        print(f"❌ Hata: {e}\n")
        return False


def start_server():
    """API sunucusunu başlat"""
    print("=" * 80)
    print("ADIM 4: API SUNUCUSU BAŞLATILIYOR")
    print("=" * 80)
    
    print("FastAPI sunucusu başlatılıyor...")
    print("\n🌐 API başarıyla başlatıldı!")
    print("-" * 80)
    print("API URL: http://localhost:8000")
    print("Swagger Doc: http://localhost:8000/docs")
    print("ReDoc: http://localhost:8000/redoc")
    print("-" * 80)
    print("\nSunucuyu durdurmak için: Ctrl+C tuşlarına basın\n")
    
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn",
            "main:app",
            "--host", "0.0.0.0",
            "--port", "8000",
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\n\nSunucu durduruldu. Hoşca kalın!")


def main():
    """Ana kurulum fonksiyonu"""
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 78 + "║")
    print("║" + "  🏥 ALZHEIMER HASTALIĞI TAHMIN API'Sİ - KURULUM".center(78) + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "=" * 78 + "╝")
    print()
    
    # 1. Paketleri yükle
    if not install_requirements():
        print("❌ Kurulum başarısız oldu. Paketler yüklenemedi.")
        sys.exit(1)
    
    # 2. CSV dosyasını kontrol et
    csv_exists = check_csv_file()
    
    # 3. Model eğit (CSV dosyası varsa)
    if csv_exists:
        if not train_model():
            print("⚠ Model eğitimi başarısız oldu. API kısıtlı olarak çalışacak.")
    
    # 4. Sunucuyu başlat
    start_server()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Kurulum sırasında bir hata oluştu: {e}")
        sys.exit(1)
