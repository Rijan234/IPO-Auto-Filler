# IPO-Auto-Filler

Automates Meroshare login and navigation to the ASBA IPO list.

Stack: Python + Playwright

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install playwright python-dotenv
playwright install chromium
cp .env.example .env
# Edit .env with your credentials
```

## Run

```bash
./venv/bin/python app/main.py
```

## Layout

- `app/config.py` — env vars, URLs, `Settings`
- `app/login.py` — login form and dashboard redirect
- `app/ipo.py` — ASBA IPO list page
- `app/main.py` — entry point / orchestration
