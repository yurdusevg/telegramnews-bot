# Telegram Haber Botu

7 kategoride RSS haberleri getiren, kategoriye göre komut ve periyodik alarm desteği bulunan Telegram botu.

## Kategoriler

- Genel
- Ekonomi
- Spor
- Teknoloji
- Dünya
- Bilim
- Kültür & Sanat

## GitHub'dan Kurulum

```powershell
git clone <REPO_URL>
cd telegram-news-bot
Copy-Item .env.example .env
```

Telegram'da `@BotFather` ile bot oluşturup tokenı `.env` dosyasındaki `TELEGRAM_BOT_TOKEN` değerine yazın.

### Windows — otomatik kurulum

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\setup.ps1
.\.venv\Scripts\python.exe bot.py
```

### Docker — önerilen sunucu kurulumu

Docker Desktop veya Docker Engine kurulu olmalı:

```powershell
Copy-Item .env.example .env
# .env dosyasına TELEGRAM_BOT_TOKEN ekleyin
docker compose up -d --build
```

Durdurma:

```powershell
docker compose down
```

### Manuel Python kurulumu

```powershell
py -m venv .venv
.\.venv\Scripts\activate
py -m pip install -r requirements.txt
py bot.py
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python bot.py
```

## Komutlar

- `/kategoriler` — 7 kategoriyi listeler
- `/haber genel` — genel haberleri getirir
- `/haber spor` — spor haberlerini getirir
- `/alarm teknoloji 30` — teknoloji haberlerini 30 dakikada bir gönderir
- `/alarmlar` — aktif alarmları gösterir
- `/alarmiptal teknoloji` — teknoloji alarmını kaldırır
