# Architecture

How the pieces fit, and why they were built this way.

## Overview

```mermaid
flowchart LR
    U[Browser<br/>React + Vite] -->|JSON over HTTP<br/>cookie session| API[Flask API<br/>:5000]
    API --> DB[(PostgreSQL)]
    API -->|upload| V[vault/<br/>originals, private]
    V --> R[PII redactor<br/>pii.py]
    R --> P[static/uploads/<br/>redacted, public]
    API -->|/api/download| P
```

## What happens on upload

```mermaid
sequenceDiagram
    participant B as Browser
    participant A as Flask API
    participant R as Redactor
    participant D as Database
    B->>A: POST /api/upload-rti (PDF + details)
    A->>A: check login, check .pdf, clean file name
    A->>A: save original to vault/
    A->>R: redact(original)
    R->>R: read text, find PII with regex
    R->>R: black out matches, remove text underneath
    R-->>A: redacted PDF + redacted text
    A->>D: save post (redacted text only)
    A-->>B: 201 Created, post_id
```

## Code map

| File | Job |
|------|-----|
| `backend/app.py` | All API routes |
| `backend/models.py` | Tables: users, posts, comments, requested topics |
| `backend/pii.py` | Finds and removes personal info from PDFs |
| `backend/config.py` | Reads settings from `.env` |
| `frontend/src/App.jsx` | All pages and components |

## Design decisions

**Redaction removes the text, not just covers it**
- A black box drawn on top still leaves text you can copy-paste
- `apply_redactions()` deletes the text under each box
- Tests check the output PDF's text layer to prove it

**Originals and redacted copies live in separate folders**
- `vault/` holds originals and has no download route
- `/api/download` can only reach `static/uploads/`
- A bug in a route can't accidentally serve an original

**Regex instead of an ML model for PII**
- RTI forms have fixed labels ("Name:", "Address:"), so rules work well
- Fast, free, no GPU, easy to test
- Trade-off: misses unusual formats (see Limitations)

**Only redacted text goes into the database**
- Search runs on `extracted_text`, which is already cleaned
- So search results can't leak PII either

**Failed searches are counted**
- A search with no results adds +1 to that keyword in `requested_rtis`
- Shows which topics people want but nobody has filed yet

**Comments are one flat table**
- Each comment has an optional `parent_id`
- One query loads all comments, then they're built into a tree in one pass (O(n))

**Uploaded files get a random prefix**
- Stops two files both named `rti.pdf` from overwriting each other

## Limitations

- **Scanned PDFs:** no text layer, so nothing is found. Needs OCR (Tesseract)
- **Missed formats:** PAN numbers and landlines aren't caught yet
- **Over-redaction:** every date is hidden, including useful ones like the reply date
- **Anonymous posts:** the name is hidden from other users, but the database still links the post to the account
- **Search:** uses `ILIKE`, which is fine for thousands of posts. Postgres full-text search would be the next step
- **No review step:** posts go public straight away, with no human check
