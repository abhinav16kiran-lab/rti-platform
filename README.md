# RTI Platform

A civic tech platform for India where citizens can search, share, and discuss government RTI (Right to Information) responses — built like a Reddit-style community around public transparency.

## Stack

| Layer | Tech |
|-------|------|
| Frontend | Next.js (React) |
| Backend | Flask (Python) |
| Database | PostgreSQL |

## Structure

```
rti-platform/
├── backend/      # Flask REST API
├── frontend/     # Next.js app
└── schema.sql    # PostgreSQL schema
```

## Getting started

**Backend**
```bash
cd backend
pip install -r requirements.txt
flask run
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```

Set up a PostgreSQL database and apply `schema.sql` before running the backend.

## License

MIT
