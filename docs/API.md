# API reference

Base URL: `http://localhost:5000/api`

Login uses a session cookie. From the browser, send requests with `credentials: 'include'`.

🔒 = must be logged in

## Auth

| Method | Path | Body | Returns |
|--------|------|------|---------|
| POST | `/auth/register` | `{email, password, name?, phone?}` | the new user (logs you in) |
| POST | `/auth/login` | `{email, password}` | the user |
| POST | `/auth/logout` 🔒 | none | message |
| GET | `/auth/me` | none | the user, or `401` |

## RTI posts

| Method | Path | Notes |
|--------|------|-------|
| GET | `/search?q=&department=` | Needs `q` or `department`. A search with no results is counted as a request |
| GET | `/departments` | List of departments that have posts |
| GET | `/posts/<id>` | One post |
| GET | `/posts/me` 🔒 | Your own posts |
| POST | `/upload-rti` 🔒 | Form data, see below |
| GET | `/download/<id>` | The **redacted** PDF |

### Upload fields (`multipart/form-data`)

| Field | Required | Example |
|-------|----------|---------|
| `rti_pdf` | yes | the PDF file |
| `title` | yes | `Ward 150 road budget` |
| `description` | yes | `Reply about road repairs` |
| `department` | yes | `BBMP` |
| `state` | no | `Karnataka` |
| `is_anonymous` | no | `true` / `false` |

### Example

```bash
# log in and save the cookie
curl -c cookie.txt -X POST localhost:5000/api/auth/register \
  -H 'Content-Type: application/json' \
  -d '{"email":"me@example.com","password":"secret","name":"Me"}'

# upload the sample file
curl -b cookie.txt localhost:5000/api/upload-rti \
  -F rti_pdf=@samples/sample_rti.pdf \
  -F title="Ward 150 roads" -F description="Road budget" -F department=BBMP
# → {"message": "...", "post_id": 1}

# search
curl 'localhost:5000/api/search?q=Ward'
```

## Comments

| Method | Path | Body |
|--------|------|------|
| GET | `/posts/<id>/comments` 🔒 | none. Returns a nested tree (`replies: [...]`) |
| POST | `/posts/<id>/comments` 🔒 | `{comment_text, parent_id?}` |

## Topic requests

| Method | Path | Body |
|--------|------|------|
| POST | `/request-rti` | `{keyword}`. Adds +1 to that topic's count |
