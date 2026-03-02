# ReelSave Klonu

Bu proje, Instagram Reels ve Müziklerini indirmeye yarayan modern bir web uygulamasıdır.

## Gereksinimler

- Python 3.8+
- Node.js 18+
- FFmpeg (Sisteminizde yüklü olmalı)
  - Ubuntu/Debian: `sudo apt update && sudo apt install ffmpeg`
  - MacOS: `brew install ffmpeg`

## Kurulum

### 1. Backend Kurulumu

Terminalde `backend` klasörüne girmeyin, ana dizinde kalın.

```bash
# Sanal ortam oluştur
python3 -m venv venv

# Sanal ortamı aktif et
source venv/bin/activate

# Bağımlılıkları yükle
pip install -r backend/requirements.txt
```

### 2. Frontend Kurulumu

```bash
cd frontend
npm install
```

## Çalıştırma

### Backend'i Başlatma

Ana dizinde ve sanal ortam aktifken:

```bash
uvicorn backend.main:app --reload
```
Backend `http://localhost:8000` adresinde çalışacaktır.

### Frontend'i Başlatma

Yeni bir terminal açın ve `frontend` dizinine gidin:

```bash
cd frontend
npm run dev
```
Uygulama `http://localhost:3000` adresinde yayında olacaktır.

## Özellikler

- Instagram Reel linki yapıştırma
- Video bilgisi ve önizleme görüntüleme
- MP4 (Video) olarak indirme
- MP3 (Ses) olarak indirme ve dönüştürme
- Geçici dosyaların otomatik temizlenmesi
