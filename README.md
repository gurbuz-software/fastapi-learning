# 🚀 Vue.js + FastAPI Öğrenme Projesi

Bu proje **Vue.js** (frontend) ve **FastAPI** (backend) teknolojilerini öğrenmek isteyen yeni başlayanlar için tasarlandı. Kodun her satırı Türkçe açıklamalarla belgelendirilmiştir.

## 📚 Ne Öğreneceksiniz?

### Backend (FastAPI)
- ✅ REST API tasarımı
- ✅ HTTP metodları (GET, POST, PUT, DELETE)
- ✅ Pydantic modelleri ile veri doğrulama
- ✅ SQLite veritabanı işlemleri
- ✅ CORS yapılandırması
- ✅ Hata yönetimi
- ✅ Async/await kullanımı

### Frontend (Vue.js)
- ✅ Vue 3 Composition API
- ✅ Reaktif veri yönetimi
- ✅ HTTP istekleri (Axios)
- ✅ Form işlemleri
- ✅ Koşullu rendering
- ✅ Event handling
- ✅ Component yaşam döngüsü

### Tam Stack Entegrasyon
- ✅ Frontend-Backend iletişimi
- ✅ API endpoint'leri kullanımı
- ✅ Hata yakalama ve kullanıcı bildirimi
- ✅ Loading states yönetimi

## 🛠️ Teknoloji Stack'i

### Backend
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI sunucusu
- **SQLite** - Hafif veritabanı
- **Pydantic** - Veri doğrulama

### Frontend
- **Vue.js 3** - Progressive JavaScript framework
- **Vite** - Hızlı geliştirme sunucusu
- **Axios** - HTTP client

## 📦 Kurulum

### Gereksinimler
- Python 3.8+
- Node.js 16+
- npm veya yarn

### 1. Projeyi Klonlayın
```bash
# Bu projeyi bilgisayarınıza indirin
git clone https://github.com/gurbuz-software/fastapi-learning.git
cd fastapi-learning
```

### 2. Backend Kurulumu
```bash
# Backend klasörüne gidin
cd backend

# Python sanal ortamı oluşturun
python3 -m venv venv

# Sanal ortamı aktifleştirin
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# Gerekli paketleri yükleyin
pip install -r requirements.txt
```

### 3. Frontend Kurulumu
```bash
# Frontend klasörüne gidin (yeni terminal açın)
cd frontend

# Gerekli paketleri yükleyin
npm install
```

## 🚀 Çalıştırma

### Backend'i Çalıştırın
```bash
cd backend
source venv/bin/activate
python main.py
```
Backend http://localhost:8000 adresinde çalışacak.

📊 **API Dokümantasyonu**: http://localhost:8000/docs

### Frontend'i Çalıştırın
```bash
cd frontend  
npm run dev
```
Frontend http://localhost:3000 adresinde çalışacak.

## 🎯 Proje Özellikleri

### ✨ Kullanıcı Yönetimi
- Kullanıcı ekleme (ad, email, yaş, şifre)
- Kullanıcı listesini görüntüleme
- Kullanıcı bilgilerini güncelleme
- Kullanıcı silme
- İstatistikleri görüntüleme

### 🔒 Güvenlik
- Şifre hashleme (SHA-256)
- Email benzersizlik kontrolü
- Form doğrulaması
- SQL injection koruması

### 🎨 Kullanıcı Arayüzü
- Responsive tasarım
- Loading states
- Hata/başarı mesajları
- Gerçek zamanlı API durumu

## 📖 Kod Yapısı

### Backend (`/backend/`)
```
├── main.py              # Ana FastAPI uygulaması
├── requirements.txt     # Python bağımlılıkları
└── kullanicilar.db     # SQLite veritabanı (otomatik oluşur)
```

### Frontend (`/frontend/`)
```
├── src/
│   ├── App.vue         # Ana Vue bileşeni
│   └── main.js         # Vue.js giriş noktası
├── index.html          # HTML template
├── package.json        # Node.js bağımlılıkları
└── vite.config.js      # Vite yapılandırması
```

## 🧠 Öğrenme Yolu

Bu projeyi inceleyerek:

1. **Backend kodlarını okuyun** - Her satır açıklanmış
2. **Frontend kodlarını inceleyin** - Vue.js konseptleri detaylandırılmış  
3. **API endpoint'lerini test edin** - Swagger UI kullanın
4. **Kodları değiştirerek deneyim kazanın**
5. **Yeni özellikler ekleyin**

## 🔧 Geliştirme Önerileri

### Eklenebilecek Özellikler
- [ ] Kullanıcı giriş sistemi
- [ ] Profil fotoğrafı upload
- [ ] Pagination (sayfalama)
- [ ] Arama ve filtreleme
- [ ] Bulk operations
- [ ] Email doğrulaması

### Teknik İyileştirmeler
- [ ] JWT authentication
- [ ] PostgreSQL entegrasyonu
- [ ] Docker containerization
- [ ] Unit testler
- [ ] CI/CD pipeline

## ❗ Yaygın Hatalar ve Çözümleri

### Backend Başlamazsa
```bash
# Port kullanımda hatası
lsof -ti:8000 | xargs kill -9

# Bağımlılık hatası
pip install --upgrade pip
pip install -r requirements.txt
```

### Frontend Başlamazsa
```bash
# Node modülleri temizle
rm -rf node_modules package-lock.json
npm install

# Port kullanımda hatası
kill -9 $(lsof -ti:3000)
```

### CORS Hatası
- Backend'in çalıştığından emin olun
- CORS ayarlarını kontrol edin (main.py içinde)

## 🤝 Katkıda Bulunma

Bu proje eğitim amaçlıdır. İyileştirme önerilerinizi paylaşmaktan çekinmeyin!

## 📞 İletişim

Sorularınız için issue açabilir veya kod üzerindeki açıklamaları inceleyebilirsiniz.

---

**🎓 İyi Öğrenmeler! Bu proje ile Vue.js ve FastAPI'nin temellerini öğrenecek, full-stack geliştirme deneyimi kazanacaksınız.**
