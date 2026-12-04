# RTI Platform

A place for Indian citizens to **share, search and discuss RTI (Right to Information) replies**, with personal details automatically blacked out before anything goes public.

People file thousands of RTI requests, but the answers end up sitting in personal inboxes. This platform collects them in one searchable place, so nobody has to file the same request twice.

## Features

- **Automatic PII redaction:** uploaded PDFs are scanned for emails, phone numbers, Aadhaar numbers, names, addresses and dates. Matches are covered with black boxes before the file is published
- **Original files stay private:** the API only ever serves the redacted copy
- **Search and filters:** by keyword, ministry/department and state
- **Threaded discussions:** comments and replies on every RTI post
- **Anonymous posting:** share a reply without showing your name
- **"Request an RTI":** users can ask for topics nobody has covered yet, and the most-requested topics are counted
- **Accounts:** register, log in, see your own posts

## How redaction works

```
Upload PDF ──► save original (private) ──► PyMuPDF reads the text
                                                 │
                                   regex rules find PII matches
                                                 │
                         black boxes drawn over each match ──► redacted PDF (public)
```

Code: [`backend/pii.py`](backend/pii.py)

## Tech stack

| Part | Tech |
|------|------|
| Frontend | React 19, Vite, Tailwind CSS, React Router |
| Backend | Flask, Flask-Login, Flask-SQLAlchemy |
| Database | PostgreSQL |
| PDF processing | PyMuPDF |

## Project structure

```
rti-platform/
├── backend/
│   ├── app.py          # REST API routes
│   ├── models.py       # Database models
│   ├── pii.py          # PII redaction pipeline
│   └── config.py       # Settings (read from .env)
├── frontend/           # React + Vite app
├── samples/            # Sample RTI PDF for testing uploads
└── schema.sql          # PostgreSQL schema
```

## Run it locally

**1. Database**
```bash
createdb rti_db
psql rti_db < schema.sql
```

**2. Backend** (runs on port 5000)
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # then edit SECRET_KEY and DATABASE_URL
python app.py
```

**3. Frontend** (runs on port 5173)
```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 and upload `samples/sample_rti.pdf` to try it.

## Known limitations

- Redaction only works on PDFs that have a text layer. **Scanned PDFs** (photos of paper) need OCR first, which isn't added yet
- PII detection is rule-based (regex), so unusual formats can slip through

## What I'd add next

- OCR for scanned PDFs (Tesseract)
- A human review step before a post goes public
- Deployment with a live demo link

## License

MIT, see [LICENSE](LICENSE).
