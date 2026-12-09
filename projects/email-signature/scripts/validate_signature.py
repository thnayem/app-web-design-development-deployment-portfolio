#!/usr/bin/env python3
"""Static checks for the self-contained HTML email signature."""
import base64, binascii, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "projects" / "email-signature" / "signature.html"
PREVIEW = ROOT / "docs" / "projects" / "email-signature" / "index.html"
REQUIRED = ["Md. Tanvir Hossain", "IT Infrastructure &amp; Operations",
"Network &amp; Systems Administration", "Best regards,", "Always Learning",
"https://wa.me/mthnayem", "https://thnayem.github.io/",
"https://linkedin.com/in/thnayem", "https://github.com/thnayem",
"tel:+8801677963499"]

class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.images=[]
    def handle_starttag(self, tag, attrs):
        if tag == "img": self.images.append(dict(attrs))
def fail(msg):
    print("FAIL:", msg); sys.exit(1)
def main():
    if not SOURCE.is_file() or not PREVIEW.is_file(): fail("source or preview missing")
    source=SOURCE.read_text(encoding="utf-8"); preview=PREVIEW.read_text(encoding="utf-8")
    p=ImageParser()
    try: p.feed(source); p.close()
    except Exception as e: fail(f"HTML parse error: {e}")
    if source != preview: fail("source and preview differ")
    if len(p.images) != 1: fail("expected exactly one portrait")
    img=p.images[0]
    if img.get("width") != "72" or img.get("height") != "72": fail("portrait must be 72x72")
    m=re.fullmatch(r"data:image/jpeg;base64,([A-Za-z0-9+/=]+)", img.get("src",""))
    if not m: fail("portrait is not an embedded Base64 JPEG")
    try: raw=base64.b64decode(m.group(1), validate=True)
    except (binascii.Error, ValueError): fail("invalid Base64 payload")
    if not raw.startswith(b"\xff\xd8\xff"): fail("payload is not JPEG")
    if re.search(r"<img[^>]+src=[\"']https?://",source,re.I): fail("external image URL detected")
    for value in REQUIRED:
        if value not in source: fail("missing required content/link: "+value)
    if 'height="40"' not in source or "margin:0 0 20px 0" not in source: fail("spacing must be 40px before and 20px after")
    if 'width="3"' not in source or "#1686e8" not in source: fail("blue vertical separator missing")
    print("PASS: HTML parses")
    print("PASS: source and preview are identical")
    print("PASS: embedded Base64 JPEG is valid and self-contained")
    print("PASS: portrait dimensions and spacing are correct")
    print("PASS: required identity, tagline and contact links are present")
if __name__ == "__main__": main()
