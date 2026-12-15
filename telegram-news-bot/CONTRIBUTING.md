# Contributing

Thank you for considering a contribution to NotifyX.

## Development Guidelines

- Keep changes focused and well documented.
- Preserve backward compatibility unless a change is explicitly proposed.
- Do not commit tokens, `.env` files, databases, or personal chat data.
- Add or update tests for behavioral changes.
- Do not describe proposed or experimental AI features as completed functionality.

## Local Setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Set `TELEGRAM_BOT_TOKEN` in `.env` before running the bot.

## Validation

```powershell
py -m compileall -q bot.py config.py database.py
py -m pytest -q
```

Docker users can validate the deployment configuration with:

```powershell
docker compose config
```

## Pull Requests

Please include:

1. A clear description of the problem and solution
2. Relevant command examples or test coverage
3. Any configuration or migration requirements
4. A list of newly introduced dependencies, if applicable
