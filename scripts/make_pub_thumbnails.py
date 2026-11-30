#!/usr/bin/env python3
"""Make publication thumbnails from each paper's highlight figure.

Usage:
    pip install pymupdf pyyaml
    python3 scripts/make_pub_thumbnails.py PDF_DIR

PDF_DIR holds one PDF per paper, named after the paper's `key` in
_data/publications.yml (for example stitchcuda.pdf). For each paper the script
finds the "Figure 1" caption in the first pages (the teaser / highlight figure),
crops the figure above it, trims white margins and writes images/pubs/<thumb>.

To override the automatic crop for a paper, add it to scripts/pub_thumb_overrides.yml:
    stitchcuda: {page: 2, figure: 2}          # use Figure 2 on page 2 instead
    lumi-agent: {page: 1, clip: [50, 80, 560, 330]}   # exact box in PDF points
"""
import os
import re
import sys

import pymupdf
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "images", "pubs")
MAX_WIDTH = 900          # pixels of the saved thumbnail
ZOOM = 3                 # render resolution multiplier
CAPTION = r"^\s*(Figure|Fig\.)\s*{n}\s*[:.|]"


def find_caption(doc, figure_no, pages):
    pat = re.compile(CAPTION.format(n=figure_no), re.I)
    for pno in pages:
        if pno >= len(doc):
            break
        page = doc[pno]
        for b in page.get_text("blocks"):
            x0, y0, x1, y1, text = b[:5]
            if pat.match(text):
                return pno, pymupdf.Rect(x0, y0, x1, y1)
    return None, None


def figure_rect(page, cap):
    """Union of drawings and images that sit above the caption in its column."""
    pw = page.rect.width
    mid = pw / 2
    full_width = cap.width > pw * 0.55 or (cap.x0 < pw * 0.4 and cap.x1 > pw * 0.6)
    if not full_width:
        # A short caption under a wide figure: look for graphics just above it that cross the middle.
        band = pymupdf.Rect(0, max(cap.y0 - 120, 0), pw, cap.y0 + 2)
        for d in page.get_drawings():
            r = d["rect"]
            if r.intersects(band) and r.x0 < mid - 20 and r.x1 > mid + 20:
                full_width = True
                break
    col = pymupdf.Rect(0, 0, pw, cap.y0) if full_width else (
        pymupdf.Rect(0, 0, mid, cap.y0) if cap.x1 <= mid + 10 else pymupdf.Rect(mid, 0, pw, cap.y0))

    # The figure starts below the last ordinary text block above the caption.
    top = 0
    for b in page.get_text("blocks"):
        r = pymupdf.Rect(b[:4])
        if r.y1 <= cap.y0 - 2 and r.intersects(col) and r.width > col.width * 0.6 and len(b[4]) > 200:
            top = max(top, r.y1)

    parts = []
    for d in page.get_drawings():
        r = d["rect"]
        if r.y0 >= top - 2 and r.y1 <= cap.y0 + 2 and r.intersects(col) and r.width * r.height > 4:
            parts.append(r)
    for im in page.get_image_info():
        r = pymupdf.Rect(im["bbox"])
        if r.y1 <= cap.y0 + 2 and r.intersects(col) and r.y0 >= top - 2:
            parts.append(r)
    # Text inside the figure (axis labels, box labels) also belongs to it.
    for b in page.get_text("blocks"):
        r = pymupdf.Rect(b[:4])
        if r.y0 >= top and r.y1 <= cap.y0 and r.intersects(col) and len(b[4]) < 200:
            parts.append(r)

    if not parts:
        return pymupdf.Rect(col.x0, top, col.x1, cap.y0)
    rect = parts[0]
    for r in parts[1:]:
        rect |= r
    return (rect & col) + (-4, -4, 4, 4)


def trim_white(pix_path):
    try:
        from PIL import Image, ImageChops
    except ImportError:
        return
    im = Image.open(pix_path).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    box = ImageChops.difference(im, bg).point(lambda v: 255 if v > 12 else 0).getbbox()
    if box:
        pad = 12
        box = (max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, im.width), min(box[3] + pad, im.height))
        im = im.crop(box)
    if im.width > MAX_WIDTH:
        im = im.resize((MAX_WIDTH, round(im.height * MAX_WIDTH / im.width)), Image.LANCZOS)
    im.save(pix_path, optimize=True)


def make_thumb(pdf_path, out_path, override=None):
    doc = pymupdf.open(pdf_path)
    override = override or {}
    if "clip" in override:
        pno = override.get("page", 1) - 1
        rect = pymupdf.Rect(override["clip"])
    else:
        fig = override.get("figure", 1)
        pages = [override["page"] - 1] if "page" in override else range(0, 4)
        pno, cap = find_caption(doc, fig, pages)
        if cap is None:
            # No caption found: fall back to the largest picture on the first two pages.
            best = None
            for p in range(min(2, len(doc))):
                for im in doc[p].get_image_info():
                    r = pymupdf.Rect(im["bbox"])
                    if best is None or r.get_area() > best[1].get_area():
                        best = (p, r)
            if best is None:
                return "no Figure 1 caption or picture found"
            pno, rect = best
        else:
            rect = figure_rect(doc[pno], cap)
    page = doc[pno]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(ZOOM, ZOOM), clip=rect & page.rect)
    pix.save(out_path)
    trim_white(out_path)
    return "page %d, box %s" % (pno + 1, tuple(round(v) for v in rect))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pdf_dir = sys.argv[1]
    with open(os.path.join(ROOT, "_data", "publications.yml")) as f:
        pubs = yaml.safe_load(f)
    ov_path = os.path.join(ROOT, "scripts", "pub_thumb_overrides.yml")
    overrides = yaml.safe_load(open(ov_path)) if os.path.exists(ov_path) else {}
    os.makedirs(OUT_DIR, exist_ok=True)
    for pub in pubs:
        pdf = os.path.join(pdf_dir, pub["key"] + ".pdf")
        if not os.path.exists(pdf):
            print("skip  %-20s (no %s)" % (pub["key"], os.path.basename(pdf)))
            continue
        out = os.path.join(OUT_DIR, pub["thumb"])
        msg = make_thumb(pdf, out, (overrides or {}).get(pub["key"]))
        print("made  %-20s %s" % (pub["key"], msg))


if __name__ == "__main__":
    main()
