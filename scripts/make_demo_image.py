"""Regenerate docs/images/redaction-before-after.png from samples/sample_rti.pdf.

Usage (from the repo root):
    pip install -r backend/requirements.txt pillow
    python scripts/make_demo_image.py
"""
import os
import sys
import tempfile

import pymupdf
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "backend"))
from pii import PIIRedactor  # noqa: E402

SRC = os.path.join(REPO, "samples", "sample_rti.pdf")
OUT_IMG = os.path.join(REPO, "docs", "images", "redaction-before-after.png")
CLIP = pymupdf.Rect(50, 50, 480, 148)  # area of the page that holds the form text


def render(pdf_path):
    page = pymupdf.open(pdf_path)[0]
    pix = page.get_pixmap(dpi=150, clip=CLIP)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def main():
    redacted_pdf = os.path.join(tempfile.mkdtemp(), "redacted.pdf")
    PIIRedactor().process_document(SRC, redacted_pdf)
    before, after = render(SRC), render(redacted_pdf)

    pad, head = 30, 60
    img = Image.new("RGB", (before.width + after.width + pad * 3, before.height + head + pad), "white")
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 28)
    except OSError:
        font = ImageFont.load_default()

    right_x = before.width + pad * 2
    draw.text((pad, 15), "Uploaded (private)", fill="#b91c1c", font=font)
    draw.text((right_x, 15), "Published (redacted)", fill="#047857", font=font)
    for x, im in ((pad, before), (right_x, after)):
        img.paste(im, (x, head))
        draw.rectangle([x - 1, head - 1, x + im.width, head + im.height], outline="#d1d5db", width=2)

    os.makedirs(os.path.dirname(OUT_IMG), exist_ok=True)
    img.save(OUT_IMG, optimize=True)
    print(f"Wrote {OUT_IMG}")


if __name__ == "__main__":
    main()
