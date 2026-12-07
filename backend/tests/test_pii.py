"""Tests for the PII redaction pipeline (backend/pii.py).

Each test writes a small real PDF, runs it through the redactor, then reads the
output PDF back. We check the text layer, not just the returned string, because
a black box drawn *on top* of text would still leak it to copy-paste.
"""
import os
import sys

import pymupdf
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pii import PIIRedactor  # noqa: E402


@pytest.fixture
def redact(tmp_path):
    """Make a PDF from lines of text, redact it, return (returned_text, pdf_text)."""
    def _run(*lines):
        src, out = tmp_path / "in.pdf", tmp_path / "out.pdf"
        doc = pymupdf.open()
        page = doc.new_page()
        page.insert_text((72, 72), "\n".join(lines), fontsize=11)
        doc.save(src)
        doc.close()

        returned = PIIRedactor().process_document(str(src), str(out))
        pdf_text = "".join(p.get_text() for p in pymupdf.open(out))
        return returned, pdf_text
    return _run


@pytest.mark.parametrize("label, value", [
    ("Email", "citizen.test@gmail.com"),
    ("Phone", "9876543210"),
    ("Phone", "+91 98765 43210"),
    ("Aadhaar", "1111 2222 3333"),
    ("Aadhaar", "111122223333"),
    ("Date", "12/03/2025"),
    ("Date", "2025-03-12"),
])
def test_pii_is_removed(redact, label, value):
    returned, pdf_text = redact(f"{label}: {value}")
    assert value not in returned
    assert "[REDACTED]" in returned
    assert value not in pdf_text, "value still in the PDF text layer"


def test_name_field_is_removed(redact):
    returned, pdf_text = redact("Applicant Name: Test Citizen", "Subject: road repairs")
    assert "Test Citizen" not in returned
    assert "Test Citizen" not in pdf_text


def test_normal_text_is_kept(redact):
    line = "Please provide details of the road repair budget for Ward 150."
    returned, pdf_text = redact(line)
    assert line in returned
    assert "Ward 150" in pdf_text


def test_sample_pdf_end_to_end(tmp_path):
    repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    out = tmp_path / "out.pdf"
    PIIRedactor().process_document(os.path.join(repo, "samples", "sample_rti.pdf"), str(out))
    text = pymupdf.open(out)[0].get_text()
    for secret in ("Test Citizen", "9876543210", "citizen.test@gmail.com", "1111 2222 3333"):
        assert secret not in text
    assert "Ward 150" in text


def test_pdf_without_text_layer_returns_empty(tmp_path):
    """Scanned PDFs have no text layer, so nothing can be found (see Known limitations)."""
    src, out = tmp_path / "blank.pdf", tmp_path / "out.pdf"
    doc = pymupdf.open()
    doc.new_page()
    doc.save(src)
    assert PIIRedactor().process_document(str(src), str(out)) == ""
