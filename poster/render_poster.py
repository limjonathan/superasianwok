#!/usr/bin/env python3
"""
Super Asian Wok - Poster Rendering Engine
Renders both Storefront Window Posters with fresh garnish-free photography:
1. 60.25" x 44.25" Master Window Poster (PNG, JPG, PDF, Preview)
2. 24" x 36" Vertical Poster (PNG, PDF, Preview)
"""

import os
import sys
import time
import socket
import subprocess
import http.server
import socketserver
import threading
from pathlib import Path
from PIL import Image

POSTER_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = POSTER_DIR.parent
OUTPUT_DIR = POSTER_DIR / "dist"
OUTPUT_DIR.mkdir(exist_ok=True)

# 60.25" x 44.25" Output Deliverables
MASTER_PNG_60x44 = OUTPUT_DIR / "superasianwok_window_poster_60.25x44.25.png"
MASTER_JPG_60x44 = OUTPUT_DIR / "superasianwok_window_poster_60.25x44.25.jpg"
PDF_60x44 = OUTPUT_DIR / "superasianwok_window_poster_60.25x44.25.pdf"
PREVIEW_JPG_60x44 = OUTPUT_DIR / "poster_preview_60.25x44.25.jpg"

# 24" x 36" Output Deliverables
MASTER_PNG_24x36 = OUTPUT_DIR / "superasianwok_opening_soon_poster_2400x3600.png"
PDF_24x36 = OUTPUT_DIR / "superasianwok_opening_soon_poster_24x36.pdf"
PREVIEW_JPG_24x36 = OUTPUT_DIR / "poster_preview.jpg"

class QuietHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

def get_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]

def render_landscape(port):
    url = f"http://127.0.0.1:{port}/poster/poster_landscape_60x44.html"
    print(f"[*] Target 60.25x44.25 Poster URL: {url}")

    # 1. Render Master High-Resolution PNG (6025 x 4425)
    print(f"[*] Rendering Master PNG 60.25x44.25 ({MASTER_PNG_60x44.name})...")
    cmd_png = [
        "chromium",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--window-size=6025,4425",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=5000",
        f"--screenshot={MASTER_PNG_60x44}",
        url
    ]
    res_png = subprocess.run(cmd_png, capture_output=True, text=True)
    if res_png.returncode != 0:
        print(f"[!] Warning: PNG screenshot failed: {res_png.stderr}")
    else:
        print(f"[✓] PNG Rendered successfully: {MASTER_PNG_60x44} ({os.path.getsize(MASTER_PNG_60x44):,} bytes)")

    # 2. Render Commercial Print Vector PDF (60.25" x 44.25")
    print(f"[*] Rendering Commercial Print PDF ({PDF_60x44.name})...")
    cmd_pdf = [
        "chromium",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=5000",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_60x44}",
        url
    ]
    res_pdf = subprocess.run(cmd_pdf, capture_output=True, text=True)
    if res_pdf.returncode != 0:
        print(f"[!] Warning: PDF generation failed: {res_pdf.stderr}")
    else:
        print(f"[✓] PDF Rendered successfully: {PDF_60x44} ({os.path.getsize(PDF_60x44):,} bytes)")

    # 3. Create Master High-Quality JPG and Preview JPG
    if MASTER_PNG_60x44.exists():
        print(f"[*] Generating Master JPG ({MASTER_JPG_60x44.name})...")
        with Image.open(MASTER_PNG_60x44) as img:
            rgb_img = img.convert("RGB")
            # Save 95% quality full-res JPG for direct printing
            rgb_img.save(MASTER_JPG_60x44, "JPEG", quality=95, optimize=True)
            print(f"[✓] Master JPG saved: {MASTER_JPG_60x44} ({os.path.getsize(MASTER_JPG_60x44):,} bytes)")

            # Save web preview
            preview = rgb_img.resize((1600, 1175), Image.Resampling.LANCZOS)
            preview.save(PREVIEW_JPG_60x44, "JPEG", quality=90)
            print(f"[✓] Preview saved: {PREVIEW_JPG_60x44} ({os.path.getsize(PREVIEW_JPG_60x44):,} bytes)")

def render_vertical(port):
    url = f"http://127.0.0.1:{port}/poster/poster.html"
    print(f"[*] Target 24x36 Poster URL: {url}")

    # 1. Render Master PNG (2400 x 3600)
    print(f"[*] Rendering 24x36 PNG ({MASTER_PNG_24x36.name})...")
    cmd_png = [
        "chromium",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--window-size=2400,3600",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=4000",
        f"--screenshot={MASTER_PNG_24x36}",
        url
    ]
    res_png = subprocess.run(cmd_png, capture_output=True, text=True)
    if res_png.returncode == 0:
        print(f"[✓] 24x36 PNG saved: {MASTER_PNG_24x36} ({os.path.getsize(MASTER_PNG_24x36):,} bytes)")

    # 2. Render 24x36 PDF
    print(f"[*] Rendering 24x36 PDF ({PDF_24x36.name})...")
    cmd_pdf = [
        "chromium",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=4000",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_24x36}",
        url
    ]
    res_pdf = subprocess.run(cmd_pdf, capture_output=True, text=True)
    if res_pdf.returncode == 0:
        print(f"[✓] 24x36 PDF saved: {PDF_24x36} ({os.path.getsize(PDF_24x36):,} bytes)")

    # 3. Downscale preview
    if MASTER_PNG_24x36.exists():
        with Image.open(MASTER_PNG_24x36) as img:
            preview = img.resize((1000, 1500), Image.Resampling.LANCZOS)
            preview.convert("RGB").save(PREVIEW_JPG_24x36, "JPEG", quality=92)
        print(f"[✓] 24x36 Preview saved: {PREVIEW_JPG_24x36} ({os.path.getsize(PREVIEW_JPG_24x36):,} bytes)")

def main():
    port = get_free_port()
    print(f"[*] Starting local asset server on port {port}...")
    
    os.chdir(PROJECT_ROOT)
    httpd = ReusableTCPServer(("", port), QuietHTTPRequestHandler)
    server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    server_thread.start()
    time.sleep(0.5)

    try:
        render_landscape(port)
        render_vertical(port)
    finally:
        httpd.shutdown()
        httpd.server_close()

    print("[★] All storefront window poster deliverables successfully rendered!")

if __name__ == "__main__":
    main()
