#!/usr/bin/env python3
"""
Generate 14" x 11" Wall Backlit Lightbox Signs for Super Asian Wok
Iterates through all 19 signature dishes and renders:
1. High-resolution Master PNGs (4200 x 3300 px) in dist/backlit/png/
2. Commercial Print PDFs (14" x 11", 1008 x 792 pt) in dist/backlit/pdf/
3. Web preview thumbnails in dist/backlit/previews/
4. Unified 19-Page PDF booklet: dist/backlit/superasianwok_all_19_backlit_signs_14x11.pdf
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

SIGN_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = SIGN_DIR.parent
BACKLIT_DIR = SIGN_DIR / "backlit"
TEMPLATE_FILE = BACKLIT_DIR / "template.html"
PAGES_DIR = BACKLIT_DIR / "pages"
PAGES_DIR.mkdir(exist_ok=True)

OUTPUT_DIR = SIGN_DIR / "dist" / "backlit"
PNG_DIR = OUTPUT_DIR / "png"
PDF_DIR = OUTPUT_DIR / "pdf"
PREVIEWS_DIR = OUTPUT_DIR / "previews"
for d in (PNG_DIR, PDF_DIR, PREVIEWS_DIR):
    d.mkdir(parents=True, exist_ok=True)

COMBINED_PDF = OUTPUT_DIR / "superasianwok_all_19_backlit_signs_14x11.pdf"

DISHES = [
    {
        "id": "roti_canai",
        "title": "ROTI CANAI",
        "tagline": "Authentic Hand-Stretched Flaky Flatbread & Spiced Curry Dhal",
        "badge": "HOUSE SIGNATURE",
        "image": "assets/roti_canai_1785969377008.jpg"
    },
    {
        "id": "salt_pepper_wings",
        "title": "SALT & PEPPER WINGS",
        "tagline": "Crispy Jumbo Wings Tossed with Garlic, Scallions & Fresh Chili",
        "badge": "POPULAR APPETIZER",
        "image": "assets/salt_pepper_wings_1785973230431.jpg"
    },
    {
        "id": "cheesesteak_spring_rolls",
        "title": "CHEESESTEAK SPRING ROLLS",
        "tagline": "Crispy Golden Wrappers with Ribeye, Onions & Melted Provolone",
        "badge": "PHILLY FUSION",
        "image": "assets/cheesesteak_spring_roll_1785973218562.jpg"
    },
    {
        "id": "beef_salad",
        "title": "THAI BEEF SALAD",
        "tagline": "Marinated Sliced Flank Steak with Crisp Greens & Lime Dressing",
        "badge": "CHEF'S SPECIAL",
        "image": "assets/beef_salad.jpg"
    },
    {
        "id": "char_kway_teow",
        "title": "CHAR KWAY TEOW",
        "tagline": "Malaysian Flat Rice Noodles Wok-Charred with Shrimp & Chives",
        "badge": "WOK-HEI NOODLES",
        "image": "assets/char_kway_teow_1786025916130.jpg"
    },
    {
        "id": "lo_mein",
        "title": "CLASSIC LO MEIN",
        "tagline": "Tender Egg Noodles Stir-Fried with Garden Vegetables in Savory Soy",
        "badge": "STREET FAVORITE",
        "image": "assets/lo_mein.jpg"
    },
    {
        "id": "beef_broccoli",
        "title": "BEEF WITH BROCCOLI",
        "tagline": "Tender Glazed Flank Steak & Crisp Steamed Broccoli Florets",
        "badge": "WOK STIR-FRY",
        "image": "assets/beef_broccoli.jpg"
    },
    {
        "id": "pepper_steak",
        "title": "PEPPER STEAK",
        "tagline": "Seared Flank Steak, Crisp Bell Peppers & Sweet Onions in Savory Jus",
        "badge": "CLASSIC ENTREE",
        "image": "assets/pepper_steak.jpg"
    },
    {
        "id": "volcano_spare_ribs",
        "title": "VOLCANO SPARE RIBS",
        "tagline": "Slow-Roasted Pork Ribs Coated in Sizzling Sweet Chili Glaze",
        "badge": "HOUSE SPECIALTY",
        "image": "assets/volcano_spare_ribs.jpg"
    },
    {
        "id": "egg_foo_young",
        "title": "EGG FOO YOUNG",
        "tagline": "Golden Cantonese Omelette Crowned with Rich Savory Brown Gravy",
        "badge": "TRADITIONAL RECIPE",
        "image": "assets/egg_foo_young.jpg"
    },
    {
        "id": "shrimp_fried_rice",
        "title": "SHRIMP FRIED RICE",
        "tagline": "Wok-Tossed Jasmine Rice with Jumbo Tiger Prawns & Scallions",
        "badge": "WOK-HEI CLASSIC",
        "image": "assets/shrimp_fried_rice.jpg"
    },
    {
        "id": "crispy_mayo_shrimp",
        "title": "CRISPY MAYONNAISE SHRIMP",
        "tagline": "Crispy Battered Prawns in Sweet Honey Mayonnaise with Candied Walnuts",
        "badge": "CHEF'S SIGNATURE",
        "image": "assets/crispy_mayonnaise_shrimp.jpg"
    },
    {
        "id": "hot_sour_soup",
        "title": "HOT & SOUR SOUP",
        "tagline": "Rich Peppery Broth with Silken Tofu, Bamboo Shoots & Wood Ear Mushrooms",
        "badge": "COMFORT SOUP",
        "image": "assets/hot_sour_soup_1786025937372.jpg"
    },
    {
        "id": "beef_chow_fun",
        "title": "BEEF CHOW FUN",
        "tagline": "Wide Flat Rice Noodles Flash-Seared over Intense Wok-Hei Fire",
        "badge": "100% WOK-HEI",
        "image": "assets/beef_chow_fun.jpg"
    },
    {
        "id": "mee_siam",
        "title": "SIGNATURE MEE SIAM",
        "tagline": "Penang Spiced Rice Vermicelli in Sweet & Tangy Tamarind Gravy",
        "badge": "MALAYSIAN HERITAGE",
        "image": "assets/mee_siam.jpg"
    },
    {
        "id": "sizzling_triple_delight",
        "title": "SIZZLING TRIPLE DELIGHT",
        "tagline": "Tiger Shrimp, Flank Steak & Chicken Sizzling with Garden Vegetables",
        "badge": "CHEF'S SPECIAL",
        "image": "assets/sizzling_triple_delight.jpg"
    },
    {
        "id": "panang_curry",
        "title": "PANANG CURRY",
        "tagline": "Slow-Simmered Coconut Milk Curry with Red Chili, Kaffir Lime & Basil",
        "badge": "THAI SPECIALTY",
        "image": "assets/thai_curry_1786025926378.jpg"
    },
    {
        "id": "tofu_garlic_sauce",
        "title": "TOFU GARLIC SAUCE",
        "tagline": "Crispy Golden Tofu & Fresh Vegetables Braised in Rich Garlic Sauce",
        "badge": "VEGETARIAN FAVORITE",
        "image": "assets/tofu_garlic_sauce.jpg"
    },
    {
        "id": "black_bean_garlic",
        "title": "BLACK BEAN GARLIC SAUCE",
        "tagline": "Wok-Seared Specialty Stir-Fry in Fermented Black Bean & Ginger Glaze",
        "badge": "SAVORY SPECIALTY",
        "image": "assets/black_bean_garlic.jpg"
    }
]

class QuietHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

def get_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]

def build_pages():
    template_raw = TEMPLATE_FILE.read_text(encoding="utf-8")
    for dish in DISHES:
        html_content = (
            template_raw.replace("{{TITLE}}", dish["title"])
                        .replace("{{TAGLINE}}", dish["tagline"])
                        .replace("{{BADGE}}", dish["badge"])
                        .replace("{{IMAGE_SRC}}", f"/{dish['image']}")
        )
        page_path = PAGES_DIR / f"{dish['id']}.html"
        page_path.write_text(html_content, encoding="utf-8")
    print(f"[✓] Generated {len(DISHES)} HTML pages in {PAGES_DIR.name}/")

def render_signs(port):
    pdf_list = []
    total = len(DISHES)
    for idx, dish in enumerate(DISHES, 1):
        dish_id = dish["id"]
        url = f"http://127.0.0.1:{port}/sign/backlit/pages/{dish_id}.html"
        png_out = PNG_DIR / f"{dish_id}_14x11.png"
        pdf_out = PDF_DIR / f"{dish_id}_14x11.pdf"
        preview_out = PREVIEWS_DIR / f"{dish_id}_preview.jpg"

        print(f"[{idx}/{total}] Rendering '{dish['title']}'...")

        # 1. Render PNG at 4200 x 3300 (300 DPI)
        cmd_png = [
            "chromium",
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--window-size=1344,1056",
            "--force-device-scale-factor=3.125",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=3000",
            f"--screenshot={png_out}",
            url
        ]
        subprocess.run(cmd_png, check=True)

        # 2. Render PDF (14" x 11", 1008 x 792 pt)
        cmd_pdf = [
            "chromium",
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=3000",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_out}",
            url
        ]
        subprocess.run(cmd_pdf, check=True)
        pdf_list.append(pdf_out)

        # 3. Create Web Preview Thumbnail (1400 x 1100)
        with Image.open(png_out) as img:
            preview = img.resize((1400, 1100), Image.Resampling.LANCZOS)
            preview.convert("RGB").save(preview_out, "JPEG", quality=90)

    # 4. Combine all PDFs into a single 19-page master PDF booklet
    print("[*] Combining all 19 PDFs into unified master print booklet...")
    cmd_unite = ["pdfunite"] + [str(p) for p in pdf_list] + [str(COMBINED_PDF)]
    subprocess.run(cmd_unite, check=True)
    print(f"[✓] Combined PDF created: {COMBINED_PDF} ({os.path.getsize(COMBINED_PDF):,} bytes)")

def main():
    build_pages()
    port = get_free_port()
    print(f"[*] Starting asset server on port {port}...")
    
    os.chdir(PROJECT_ROOT)
    httpd = ReusableTCPServer(("", port), QuietHTTPRequestHandler)
    server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    server_thread.start()
    time.sleep(0.5)

    try:
        render_signs(port)
    finally:
        httpd.shutdown()
        httpd.server_close()

    print("[★] All 19 Wall Backlit Lightbox Signs successfully generated!")

if __name__ == "__main__":
    main()
