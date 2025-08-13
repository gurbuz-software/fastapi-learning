# FastAPI kütüphanesini ve diğer gerekli modülleri içe aktarıyoruz
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware  # Frontend ile backend arasındaki CORS sorununu çözmek için
from pydantic import BaseModel  # Veri modellerini oluşturmak için
from typing import List, Optional  # Tip belirtmek için
import sqlite3  # Veritabanı işlemleri için
import hashlib  # Şifre hashleme için
import json

# FastAPI uygulamasını başlatıyoruz
app = FastAPI(
    title="Öğrenme Projesi API",  # API'nin başlığı
    description="Vue.js ve FastAPI öğrenmek için basit kullanıcı yönetimi sistemi",  # API açıklaması
    version="1.0.0"  # Versiyon bilgisi
)

# CORS (Cross-Origin Resource Sharing) ayarları
# Frontend (Vue.js) ile backend (FastAPI) arasındaki iletişimi sağlar
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Vue.js'in çalışacağı portlar
    allow_credentials=True,  # Kimlik doğrulama bilgilerini gönderebilir
    allow_methods=["*"],  # Tüm HTTP metodlarına (GET, POST, PUT, DELETE) izin ver
    allow_headers=["*"],  # Tüm başlıklara izin ver
)

# Pydantic modelleri - API'de kullanacağımız veri yapılarını tanımlar
class Kullanici(BaseModel):
    """Kullanıcı bilgilerini tutan model"""
    id: Optional[int] = None  # Kullanıcı ID'si (opsiyonel, veritabanı otomatik verir)
    ad: str  # Kullanıcının adı (zorunlu)
    email: str  # Email adresi (zorunlu)
    yas: int  # Yaş bilgisi (zorunlu)

class KullaniciOlustur(BaseModel):
    """Yeni kullanıcı oluştururken kullanılan model"""
    ad: str
    email: str
    yas: int
    sifre: str  # Şifre sadece oluştururken gerekli

class KullaniciGuncelle(BaseModel):
    """Kullanıcı güncellerken kullanılan model"""
    ad: Optional[str] = None  # İsteğe bağlı - sadece değiştirmek istenen alanlar
    email: Optional[str] = None
    yas: Optional[int] = None

# Veritabanı bağlantısı oluşturan fonksiyon
def veritabani_baglan():
    """SQLite veritabanına bağlanır ve cursor döner"""
    # SQLite veritabanı dosyası oluştur/bağlan
    conn = sqlite3.connect("kullanicilar.db")
    # Dictionary formatında sonuç almak için
    conn.row_factory = sqlite3.Row
    return conn

# Veritabanını başlat (tablo oluştur)
def veritabani_baslat():
    """Veritabanı tablolarını oluşturur"""
    conn = veritabani_baglan()
    cursor = conn.cursor()
    
    # Kullanıcılar tablosu oluştur
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS kullanicilar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Otomatik artan birincil anahtar
            ad TEXT NOT NULL,                      -- Kullanıcı adı (boş olamaz)
            email TEXT UNIQUE NOT NULL,            -- Email (benzersiz ve boş olamaz)
            yas INTEGER NOT NULL,                  -- Yaş (boş olamaz)
            sifre_hash TEXT NOT NULL              -- Hashlenmiş şifre (boş olamaz)
        )
    """)
    
    conn.commit()  # Değişiklikleri kaydet
    conn.close()   # Bağlantıyı kapat

# Şifre hashleme fonksiyonu
def sifre_hashle(sifre: str) -> str:
    """Verilen şifreyi SHA-256 ile hashler"""
    return hashlib.sha256(sifre.encode()).hexdigest()

# Uygulama başlarken veritabanını başlat
veritabani_baslat()

# API Endpoint'leri (URL yolları)

@app.get("/")
async def ana_sayfa():
    """Ana sayfa - API'nin çalıştığını gösterir"""
    return {
        "mesaj": "Vue.js + FastAPI Öğrenme Projesi API'si",
        "durum": "Çalışıyor",
        "dokumantasyon": "/docs"  # Swagger dokümantasyon sayfası
    }

@app.get("/kullanicilar", response_model=List[Kullanici])
async def tum_kullanicilari_getir():
    """Tüm kullanıcıları listeler (şifreler hariç)"""
    conn = veritabani_baglan()
    cursor = conn.cursor()
    
    # Kullanıcıları getir (şifre hariç)
    cursor.execute("SELECT id, ad, email, yas FROM kullanicilar")
    kullanicilar = cursor.fetchall()
    
    conn.close()
    
    # SQLite Row objelerini dictionary'e çevir
    return [dict(kullanici) for kullanici in kullanicilar]

@app.get("/kullanicilar/{kullanici_id}", response_model=Kullanici)
async def kullanici_getir(kullanici_id: int):
    """Belirli bir kullanıcının bilgilerini getirir"""
    conn = veritabani_baglan()
    cursor = conn.cursor()
    
    # Belirli kullanıcıyı ara
    cursor.execute("SELECT id, ad, email, yas FROM kullanicilar WHERE id = ?", (kullanici_id,))
    kullanici = cursor.fetchone()
    
    conn.close()
    
    # Kullanıcı bulunamazsa hata fırlat
    if kullanici is None:
        raise HTTPException(status_code=404, detail="Kullanıcı bulunamadı")
    
    return dict(kullanici)

@app.post("/kullanicilar", response_model=Kullanici)
async def kullanici_olustur(kullanici: KullaniciOlustur):
    """Yeni kullanıcı oluşturur"""
    conn = veritabani_baglan()
    cursor = conn.cursor()
    
    try:
        # Şifreyi hashle
        sifre_hash = sifre_hashle(kullanici.sifre)
        
        # Yeni kullanıcıyı veritabanına ekle
        cursor.execute("""
            INSERT INTO kullanicilar (ad, email, yas, sifre_hash)
            VALUES (?, ?, ?, ?)
        """, (kullanici.ad, kullanici.email, kullanici.yas, sifre_hash))
        
        # Oluşturulan kullanıcının ID'sini al
        kullanici_id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        
        # Oluşturulan kullanıcıyı döner (şifre hariç)
        return Kullanici(
            id=kullanici_id,
            ad=kullanici.ad,
            email=kullanici.email,
            yas=kullanici.yas
        )
        
    except sqlite3.IntegrityError:
        # Email zaten varsa hata fırlat
        conn.close()
        raise HTTPException(status_code=400, detail="Bu email adresi zaten kullanılıyor")

@app.put("/kullanicilar/{kullanici_id}", response_model=Kullanici)
async def kullanici_guncelle(kullanici_id: int, guncelleme: KullaniciGuncelle):
    """Var olan kullanıcının bilgilerini günceller"""
    conn = veritabani_baglan()
    cursor = conn.cursor()
    
    # Önce kullanıcının var olup olmadığını kontrol et
    cursor.execute("SELECT id FROM kullanicilar WHERE id = ?", (kullanici_id,))
    if cursor.fetchone() is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Kullanıcı bulunamadı")
    
    # Güncelleme alanlarını hazırla
    guncelleme_alanlari = []
    parametreler = []
    
    # Sadece gönderilen alanları güncelle
    if guncelleme.ad is not None:
        guncelleme_alanlari.append("ad = ?")
        parametreler.append(guncelleme.ad)
    
    if guncelleme.email is not None:
        guncelleme_alanlari.append("email = ?")
        parametreler.append(guncelleme.email)
    
    if guncelleme.yas is not None:
        guncelleme_alanlari.append("yas = ?")
        parametreler.append(guncelleme.yas)
    
    # Eğer hiçbir alan güncellenmiyorsa
    if not guncelleme_alanlari:
        conn.close()
        raise HTTPException(status_code=400, detail="Güncellenecek alan belirtilmedi")
    
    # Kullanıcı ID'sini parametre listesine ekle
    parametreler.append(kullanici_id)
    
    try:
        # Güncelleme sorgusunu çalıştır
        sorgu = f"UPDATE kullanicilar SET {', '.join(guncelleme_alanlari)} WHERE id = ?"
        cursor.execute(sorgu, parametreler)
        
        conn.commit()
        
        # Güncellenmiş kullanıcıyı getir
        cursor.execute("SELECT id, ad, email, yas FROM kullanicilar WHERE id = ?", (kullanici_id,))
        guncel_kullanici = cursor.fetchone()
        
        conn.close()
        
        return dict(guncel_kullanici)
        
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(status_code=400, detail="Bu email adresi zaten kullanılıyor")

@app.delete("/kullanicilar/{kullanici_id}")
async def kullanici_sil(kullanici_id: int):
    """Kullanıcıyı siler"""
    conn = veritabani_baglan()
    cursor = conn.cursor()
    
    # Kullanıcıyı sil
    cursor.execute("DELETE FROM kullanicilar WHERE id = ?", (kullanici_id,))
    
    # Eğer hiç satır silinmediyse kullanıcı yoktu
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Kullanıcı bulunamadı")
    
    conn.commit()
    conn.close()
    
    return {"mesaj": f"Kullanıcı {kullanici_id} başarıyla silindi"}

@app.get("/istatistikler")
async def istatistikler():
    """Kullanıcı istatistiklerini getirir"""
    conn = veritabani_baglan()
    cursor = conn.cursor()
    
    # Toplam kullanıcı sayısı
    cursor.execute("SELECT COUNT(*) as toplam FROM kullanicilar")
    toplam = cursor.fetchone()["toplam"]
    
    # Ortalama yaş
    cursor.execute("SELECT AVG(yas) as ortalama_yas FROM kullanicilar")
    ortalama_yas = cursor.fetchone()["ortalama_yas"]
    
    # En genç ve en yaşlı
    cursor.execute("SELECT MIN(yas) as en_genc, MAX(yas) as en_yasli FROM kullanicilar")
    yas_araligi = cursor.fetchone()
    
    conn.close()
    
    return {
        "toplam_kullanici": toplam,
        "ortalama_yas": round(ortalama_yas, 2) if ortalama_yas else 0,
        "en_genc": yas_araligi["en_genc"],
        "en_yasli": yas_araligi["en_yasli"]
    }

# Uygulama çalıştırma kodu (geliştirme için)
if __name__ == "__main__":
    import uvicorn
    # Uvicorn sunucusu ile uygulamayı çalıştır
    uvicorn.run(app, host="0.0.0.0", port=8000)
