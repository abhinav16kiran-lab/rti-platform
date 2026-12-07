"""API tests. They use a temporary SQLite database, so no Postgres is needed."""
import io
import os
import sys
import tempfile

import pymupdf
import pytest

BACKEND = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE = os.path.join(os.path.dirname(BACKEND), "samples", "sample_rti.pdf")

# Settings must exist before app.py is imported
_tmp = tempfile.mkdtemp()
os.environ.setdefault("SECRET_KEY", "test-secret")
os.environ["DATABASE_URL"] = f"sqlite:///{os.path.join(_tmp, 'test.db')}"
sys.path.insert(0, BACKEND)
from app import app  # noqa: E402


@pytest.fixture
def client(tmp_path):
    app.root_path = str(tmp_path)  # keep uploaded files out of the repo
    app.config["TESTING"] = True
    with app.test_client() as c:
        email = f"user{os.urandom(4).hex()}@example.com"
        r = c.post("/api/auth/register", json={"email": email, "password": "pw12345", "name": "Tester"})
        assert r.status_code == 200
        yield c


def make_pdf(text):
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 72), text)
    return io.BytesIO(doc.tobytes())


def upload(client, pdf, filename="rti.pdf", title="Ward 150 roads"):
    return client.post("/api/upload-rti", content_type="multipart/form-data", data={
        "rti_pdf": (pdf, filename),
        "title": title,
        "description": "Road repair budget",
        "department": "BBMP",
    })


def test_upload_search_download(client):
    with open(SAMPLE, "rb") as f:
        r = upload(client, io.BytesIO(f.read()))
    assert r.status_code == 201
    post_id = r.get_json()["post_id"]

    results = client.get("/api/search?q=Ward").get_json()
    assert any(p["id"] == post_id for p in results)

    pdf = client.get(f"/api/download/{post_id}").data
    text = pymupdf.open(stream=pdf, filetype="pdf")[0].get_text()
    assert "9876543210" not in text
    assert "Ward 150" in text


def test_same_filename_does_not_overwrite(client):
    a = upload(client, make_pdf("First document"), title="A").get_json()["post_id"]
    b = upload(client, make_pdf("Second document"), title="B").get_json()["post_id"]

    text_a = pymupdf.open(stream=client.get(f"/api/download/{a}").data, filetype="pdf")[0].get_text()
    assert "First document" in text_a


def test_rejects_non_pdf(client):
    r = upload(client, io.BytesIO(b"hello"), filename="notes.txt")
    assert r.status_code == 400


def test_upload_needs_login():
    with app.test_client() as c:
        assert upload(c, make_pdf("x")).status_code == 401
