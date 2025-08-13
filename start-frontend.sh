#!/bin/bash

# Frontend çalıştırma script'i  
# Bu script Vue.js frontend'ini başlatır

echo "🌐 Vue.js Frontend başlatılıyor..."

# Frontend klasörüne geç
cd frontend

# Node modüllerinin yüklü olup olmadığını kontrol et
if [ ! -d "node_modules" ]; then
    echo "📦 Node.js paketleri yükleniyor..."
    npm install
else
    echo "✅ Node.js paketleri zaten yüklü"
fi

echo "🚀 Geliştirme sunucusu başlatılıyor..."
echo "🌐 Frontend: http://localhost:3000"
echo "🔗 Backend bağlantısı: http://localhost:8000"
echo ""
echo "⚠️  Backend'in çalıştığından emin olun!"
echo "⏹️  Durdurmak için Ctrl+C tuşlarına basın"

# Vue.js geliştirme sunucusunu başlat
npm run dev
