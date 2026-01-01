"""
Model Eğitimi ve Kaydetme Scripti
Bu script, Jupyter notebook'taki modeli eğitip joblib formatında kaydeder.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import joblib
import os
import warnings

warnings.filterwarnings('ignore')

def train_and_save_model(csv_path, output_dir="models"):
    """
    Modeli eğit ve kaydet
    
    Parameters:
    - csv_path: CSV dosyasının yolu
    - output_dir: Model dosyalarının kaydedileceği dizin
    """
    
    # Output dizini oluştur
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print("=" * 80)
    print("MODEL EĞİTİMİ BAŞLANIYOR")
    print("=" * 80)
    
    # Veriyi yükle
    print("\n1. Veri yükleniyor...")
    df = pd.read_csv(csv_path)
    print(f"   ✓ {len(df)} satır, {len(df.columns)} sütun yüklendi")
    
    # Hedef değişkeni belirle
    target_column = 'Diagnosis'
    
    # Hasta ID ve Doktor bilgisini sil
    if 'Patient ID' in df.columns:
        df = df.drop('Patient ID', axis=1)
    if 'Doctor ID' in df.columns:
        df = df.drop('Doctor ID', axis=1)
    
    # NaN değerleri kontrol et ve temizle
    print(f"\n2. Eksik değer kontrolü...")
    print(f"   Eksik değer sayısı: {df.isnull().sum().sum()}")
    df = df.dropna()
    print(f"   ✓ Eksik değerler temizlendi ({len(df)} satır kaldı)")
    
    # Özellikler ve hedef değişkeni ayır
    X = df.drop(columns=[target_column])
    y = df[target_column]
    
    print(f"\n3. Veri seti özeti:")
    print(f"   - Toplam örnekler: {len(X)}")
    print(f"   - Özelliklerin sayısı: {X.shape[1]}")
    print(f"   - Sağlıklı (0): {(y == 0).sum()}")
    print(f"   - Alzheimer (1): {(y == 1).sum()}")
    
    # Eğitim ve test veri seti oluştur
    print(f"\n4. Eğitim ve test veri seti oluşturuluyor...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"   ✓ Eğitim seti: {len(X_train)} örnek")
    print(f"   ✓ Test seti: {len(X_test)} örnek")
    
    # Veriyi standardize et
    print(f"\n5. Veri standardizasyonu...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    print(f"   ✓ Veriler standardize edildi")
    
    # Model eğit
    print(f"\n6. Model eğitiliyor...")
    print(f"   Algoritma: Random Forest (100 ağaç)")
    
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2
    )
    
    model.fit(X_train_scaled, y_train)
    print(f"   ✓ Model eğitimi tamamlandı")
    
    # Tahmin ve değerlendirme
    print(f"\n7. Model performansı değerlendiriliyor...")
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
    
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f"   Accuracy:  {accuracy:.4f}")
    print(f"   Precision: {precision:.4f}")
    print(f"   Recall:    {recall:.4f}")
    print(f"   F1-Score:  {f1:.4f}")
    print(f"   ROC-AUC:   {roc_auc:.4f}")
    
    # Modeli kaydet
    print(f"\n8. Model ve scaler kaydediliyor...")
    
    model_path = os.path.join(output_dir, "best_model.pkl")
    scaler_path = os.path.join(output_dir, "scaler.pkl")
    features_path = os.path.join(output_dir, "feature_names.pkl")
    
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)
    joblib.dump(X.columns.tolist(), features_path)
    
    print(f"   ✓ Model kaydedildi: {model_path}")
    print(f"   ✓ Scaler kaydedildi: {scaler_path}")
    print(f"   ✓ Özellikler kaydedildi: {features_path}")
    
    # Özet bilgiler
    print("\n" + "=" * 80)
    print("MODEL EĞİTİMİ TAMAMLANDI")
    print("=" * 80)
    print(f"\nÖzelliklerin sayısı: {len(X.columns)}")
    print(f"Özellikler: {', '.join(X.columns[:5])}...")
    print(f"\nModel dosyaları şu dizinde kaydedildi: {os.path.abspath(output_dir)}")
    
    return model, scaler, X.columns.tolist()


if __name__ == "__main__":
    # CSV dosyasının yolunu belirle
    csv_path = "alzheimers_disease_data.csv"
    
    # CSV dosyasının varlığını kontrol et
    if not os.path.exists(csv_path):
        print(f"❌ Hata: CSV dosyası bulunamadı: {csv_path}")
        print("Lütfen 'alzheimers_disease_data.csv' dosyasını bu dizine yerleştirin.")
    else:
        # Model eğit ve kaydet
        train_and_save_model(csv_path)
