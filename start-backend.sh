#!/bin/bash

# Backend çalıştırma script'i
# Bu script backend sunucusunu başlatır

echo "🚀 FastAPI Backend başlatılıyor..."

# Backend klasörüne geç
cd backend

# Python sanal ortamını aktifleştir (eğer varsa)
if [ -d "venv" ]; then
    echo "📦 Python sanal ortamı aktifleştiriliyor..."
    source venv/bin/activate
else
    echo "⚠️ Python sanal ortamı bulunamadı. Lütfen önce kurulum yapın:"
    echo "   cd backend && python -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
fi

# Gerekli paketlerin yüklü olup olmadığını kontrol et
echo "🔍 Gerekli paketler kontrol ediliyor..."
python -c "import fastapi, uvicorn" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Gerekli paketler yüklü değil. Paketler yükleniyor..."
    pip install -r requirements.txt
fi

echo "🌟 Backend sunucusu başlatılıyor..."
echo "📊 API Dokümantasyonu: http://localhost:8000/docs"
echo "🔗 Ana API: http://localhost:8000"
echo ""
echo "⏹️  Durdurmak için Ctrl+C tuşlarına basın"

# FastAPI uygulamasını çalıştır
python main.py
