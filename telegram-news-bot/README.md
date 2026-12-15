# NotifyX — Telegram News Bot

NotifyX is an open-source Telegram news bot for delivering RSS-based news to individual chats. It provides seven news categories, category-specific commands, and persistent scheduled alerts.

## Current Features

- **Seven news categories:** General, Economy, Sports, Technology, World, Science, and Culture & Arts
- **Category commands:** Request the latest items for a selected category
- **Scheduled alerts:** Receive category news automatically at intervals from 5 to 1,440 minutes
- **Persistent subscriptions:** Alarm settings are stored in SQLite and restored when the bot restarts
- **Alarm management:** List or cancel existing category alerts
- **Deployment options:** Run with Python on Windows/Linux or with Docker
- **Automated checks:** GitHub Actions compiles the Python modules on every push and pull request

## Project Status

The RSS aggregation and scheduled Telegram delivery features are implemented. The project is not a hosted service and requires a bot token plus an active Python or Docker runtime.

AI capabilities referenced as **NotifyX's future AI features** are **not yet complete**. They may include topic classification, summarization, personalization, and duplicate detection. They are not represented by the current implementation and will be documented and released only as they become available.

## Bot Commands

| Command | Description |
|---|---|
| `/start` | Show the welcome message and available commands |
| `/kategoriler` | List all supported news categories |
| `/haber <category>` | Fetch up to five recent items from a category |
| `/alarm <category> <minutes>` | Schedule recurring news for a category |
| `/alarmlar` | List active alarms for the current chat |
| `/alarmiptal <category>` | Cancel an active category alarm |

### Examples

```text
/haber technology
/alarm technology 30
/alarmlar
/alarmiptal technology
```

> Example category keys are `genel`, `ekonomi`, `spor`, `teknoloji`, `dunya`, `bilim`, and `kultur`.

## Quick Start

### 1. Create a Telegram bot

Create a bot with [@BotFather](https://t.me/BotFather) and copy its token.

### 2. Configure the repository

```powershell
git clone <REPOSITORY_URL>
cd telegram-news-bot
Copy-Item .env.example .env
```

Set the token in `.env`:

```dotenv
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
```

## Installation

### Windows — automated setup

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\setup.ps1
.\.venv\Scripts\python.exe bot.py
```

### Python — manual setup

Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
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

### Docker

Docker Desktop or Docker Engine is required:

```powershell
Copy-Item .env.example .env
# Add TELEGRAM_BOT_TOKEN to .env
docker compose up -d --build
```

Stop the bot:

```powershell
docker compose down
```

The SQLite database is stored in the `bot-data` Docker volume, preserving alarms across container restarts.

## Architecture

- `bot.py` — Telegram command handlers and recurring jobs
- `config.py` — category definitions and RSS feed configuration
- `database.py` — SQLite alarm persistence
- `Dockerfile` and `docker-compose.yml` — containerized deployment
- `.github/workflows/python.yml` — continuous syntax and import checks

## Data Sources

News is retrieved from public RSS feeds. Feed availability and response quality are controlled by the external providers. NotifyX does not rewrite or republish content; the bot sends headlines and links back to the original sources.

## Security and Privacy

- Telegram credentials are supplied through environment variables.
- `.env` and SQLite database files are excluded from Git.
- Only chat IDs, selected categories, and alarm intervals are persisted locally.
- No Telegram message content is sent to a third-party AI service in the current implementation.

Please report security concerns through the process described in [SECURITY.md](SECURITY.md).

## Development Roadmap

Planned work is not implemented unless it is explicitly documented in this repository:

- Broader and configurable RSS provider support
- Automated test coverage for handlers and scheduling
- Improved error handling and feed-health monitoring
- Optional AI-assisted topic classification
- Optional AI-assisted summarization and personalization
- Duplicate detection and source-deduplication

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes. Keep pull requests focused, preserve the existing behavior, and add tests for new functionality.

## License

Licensed under the [MIT License](LICENSE).
