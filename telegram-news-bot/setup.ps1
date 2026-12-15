$ErrorActionPreference = "Stop"

Write-Host "Telegram Haber Botu kurulumu baslatiliyor..."

if (-not (Test-Path ".env") -and (Test-Path ".env.example")) {
    Copy-Item ".env.example" ".env"
    Write-Host ".env olusturuldu. Lutfen TELEGRAM_BOT_TOKEN degerini doldurun."
}

if (-not (Test-Path ".venv")) {
    py -m venv .venv
}

& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt

Write-Host "Kurulum tamamlandi. Terminalde su komutla calistirin:"
Write-Host ".\.venv\Scripts\python.exe bot.py"
