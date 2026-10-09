#!/usr/bin/env python3
"""
Render Super Asian Wok Outdoor Storefront Sign to:
1. Master PNG (4000 x 3000 px)
2. Commercial Print PDF (48" x 36")
3. Web Preview JPG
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

SIGN_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SIGN_DIR.parent
OUTPUT_DIR = SIGN_DIR / "dist"
OUTPUT_DIR.mkdir(exist_ok=True)

PNG_OUTPUT = OUTPUT_DIR / "superasianwok_outdoor_sign_4000x3000.png"
PDF_OUTPUT = OUTPUT_DIR / "superasianwok_outdoor_sign.pdf"
PREVIEW_OUTPUT = OUTPUT_DIR / "outdoor_sign_preview.jpg"

class QuietHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

def get_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]

def main():
    port = get_free_port()
    print(f"[*] Starting local server on port {port}...")
    
    os.chdir(PROJECT_ROOT)
    httpd = ReusableTCPServer(("", port), QuietHTTPRequestHandler)
    server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    server_thread.start()
    time.sleep(0.5)

    url = f"http://127.0.0.1:{port}/sign/sign_outdoor.html"
    print(f"[*] Target Sign URL: {url}")

    # 1. Render Master PNG (4000 x 3000)
    print(f"[*] Rendering Master PNG ({PNG_OUTPUT.name})...")
    cmd_png = [
        "chromium",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--window-size=4000,3000",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=4000",
        f"--screenshot={PNG_OUTPUT}",
        url
    ]
    subprocess.run(cmd_png, check=True)
    print(f"[✓] Master PNG saved: {PNG_OUTPUT} ({os.path.getsize(PNG_OUTPUT):,} bytes)")

    # 2. Render Commercial Print PDF (48" x 36")
    print(f"[*] Rendering Commercial Print PDF ({PDF_OUTPUT.name})...")
    cmd_pdf = [
        "chromium",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=4000",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_OUTPUT}",
        url
    ]
    subprocess.run(cmd_pdf, check=True)
    print(f"[✓] Commercial PDF saved: {PDF_OUTPUT} ({os.path.getsize(PDF_OUTPUT):,} bytes)")

    # 3. Create Web Preview
    if PNG_OUTPUT.exists():
        with Image.open(PNG_OUTPUT) as img:
            preview = img.resize((1200, 900), Image.Resampling.LANCZOS)
            preview.convert("RGB").save(PREVIEW_OUTPUT, "JPEG", quality=92)
        print(f"[✓] Preview saved: {PREVIEW_OUTPUT} ({os.path.getsize(PREVIEW_OUTPUT):,} bytes)")

    httpd.shutdown()
    httpd.server_close()
    print("[★] Outdoor storefront sign generation complete!")

if __name__ == "__main__":
    main()
