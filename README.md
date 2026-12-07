# RTI Platform

> Share, search and discuss RTI (Right to Information) replies, with personal details blacked out automatically before anything goes public.

[![CI](https://github.com/abhinav16kiran-lab/rti-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/abhinav16kiran-lab/rti-platform/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white)
![React](https://img.shields.io/badge/react-19-61DAFB?logo=react&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/postgres-16-4169E1?logo=postgresql&logoColor=white)

![An RTI form before and after redaction: name, phone, email and Aadhaar are blacked out](docs/images/redaction-before-after.png)

## Why

People in India file thousands of RTI requests, but the replies end up sitting in personal inboxes. Someone else then files the same request again and waits 30 days for the same answer.

This platform puts those replies in one searchable place. The hard part is privacy: RTI forms are full of names, phone numbers and Aadhaar numbers. So every upload is redacted **before** it's published, and the original is never served.

## Quick start

```bash
git clone https://github.com/abhinav16kiran-lab/rti-platform
cd rti-platform
docker compose up --build
```

Open **http://localhost:5173**, sign up, and upload [`samples/sample_rti.pdf`](samples/sample_rti.pdf) to watch the redaction work.

## Features

- 🔒 **Automatic redaction:** emails, phone numbers, Aadhaar, names, addresses and dates
- 🗄️ **Originals stay private:** only the redacted copy can be downloaded
- 🔍 **Search:** by keyword (including text inside the PDF) and department
- 💬 **Threaded discussions:** replies nested to any depth
- 🙈 **Anonymous posting:** hide your name on a post
- 📈 **Topic demand:** searches that find nothing are counted, showing which RTIs people want filed

## How redaction works

```
Upload PDF ──► save original to vault/ (never served)
                     │
                     ▼
          PyMuPDF reads the text layer
                     │
                     ▼
        regex rules find PII on each page
                     │
                     ▼
   black box drawn AND text underneath deleted
                     │
                     ▼
     redacted PDF ──► static/uploads/ (public)
```

The text under each box is **deleted**, not just covered, so it can't be copy-pasted back out. The tests check this.

Code: [`backend/pii.py`](backend/pii.py) · More detail: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)

## Tech stack

| Part | Tech |
|------|------|
| Frontend | React 19, Vite, Tailwind CSS, React Router |
| Backend | Flask, Flask-Login, Flask-SQLAlchemy |
| Database | PostgreSQL |
| PDF processing | PyMuPDF |
| Dev & CI | Docker Compose, pytest, GitHub Actions |

## Project structure

```
rti-platform/
├── backend/
│   ├── app.py              # API routes
│   ├── models.py           # Database tables
│   ├── pii.py              # Redaction pipeline
│   ├── config.py           # Settings from .env
│   └── tests/              # pytest tests
├── frontend/               # React + Vite app
├── docs/
│   ├── ARCHITECTURE.md     # Diagrams + design decisions
│   └── API.md              # Every endpoint, with examples
├── samples/                # Fake RTI PDF for testing
├── docker-compose.yml      # db + backend + frontend
└── Makefile                # Shortcuts: make up, make test, ...
```

## Run it without Docker

You need Python 3.12+, Node 20+ and PostgreSQL.

**1. Database**
```bash
createdb rti_db          # tables are created automatically on first start
```

**2. Backend** (port 5000)
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env     # then set SECRET_KEY and DATABASE_URL
python app.py
```

**3. Frontend** (port 5173)
```bash
cd frontend
npm install
npm run dev
```

## Common commands

```
make up        Run everything in Docker
make test      Run the backend tests
make backend   Run the API locally
make frontend  Run the React dev server
make help      See all commands
```

## Tests

```bash
make test
```

- **Redaction tests:** build real PDFs, redact them, then check the text is gone from the output file
- **API tests:** upload, search and download through the real routes, using a temporary SQLite database (no Postgres needed)

## Documentation

- [Architecture and design decisions](docs/ARCHITECTURE.md)
- [API reference](docs/API.md)
- [Contributing](CONTRIBUTING.md)

## Known limitations

- **Scanned PDFs** (photos of paper) have no text layer, so nothing gets redacted. Needs OCR first
- **Rule-based detection:** unusual formats can slip through. PAN numbers and landlines aren't caught yet
- **Over-redaction:** all dates are hidden, including useful ones like the reply date
- **No review step:** posts go public immediately

## Roadmap

- [x] Redaction that really removes the text
- [x] Threaded comments and anonymous posts
- [x] One-command Docker setup, tests and CI
- [ ] OCR for scanned PDFs (Tesseract)
- [ ] PAN and landline detection
- [ ] Human review before a post goes public
- [ ] Filter search by state
- [ ] Public demo deployment

## Contributing

Pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). **Never commit real personal data.**

## License

[MIT](LICENSE)
