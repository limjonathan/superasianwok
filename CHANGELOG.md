# CHANGELOG.md — Super Asian Wok

## [2026-10-09] - Outdoor Storefront Sign & 14"x11" Wall Backlit Lightbox Signs
### Added
- **Outdoor Storefront Sign** (`sign/`):
  - Faithfully recreated commercial sign layout matching the AI reference concept: canary yellow background, 3D red "SUPER", bold green "ASIAN WOK", red "TAKEOUT & DELIVERY", and red "TEL: 215-455-6375".
  - Rendered master print assets in `sign/dist/`:
    - `superasianwok_outdoor_sign_4000x3000.png` (4000 × 3000 px, 371 KB).
    - `superasianwok_outdoor_sign.pdf` (48" × 36" commercial vector print PDF, 34 KB).
    - `outdoor_sign_preview.jpg` (1200 × 900 px).
- **14" × 11" Wall Backlit Lightbox Signs** (`sign/backlit/`):
  - Designed luxury duratrans backlit template with illuminated gold border plaques, brand pill header, red signature badges, and full-bleed culinary photography.
  - Generated photorealistic luxury culinary photography for missing menu items:
    - `assets/beef_broccoli.jpg` (Beef with Broccoli)
    - `assets/volcano_spare_ribs.jpg` (Volcano Spare Ribs)
    - `assets/crispy_mayonnaise_shrimp.jpg` (Crispy Mayonnaise Shrimp)
  - Rendered 19 complete 14" × 11" wall backlit signs at 300 DPI (4200 × 3300 px PNGs and 1008 × 792 pt PDFs) in `sign/dist/backlit/`:
    1. Roti Canai (`roti_canai_14x11.png`, `roti_canai_14x11.pdf`)
    2. Salt & Pepper Wings (`salt_pepper_wings_14x11.png`, `salt_pepper_wings_14x11.pdf`)
    3. Cheesesteak Spring Rolls (`cheesesteak_spring_rolls_14x11.png`, `cheesesteak_spring_rolls_14x11.pdf`)
    4. Thai Beef Salad (`beef_salad_14x11.png`, `beef_salad_14x11.pdf`)
    5. Char Kway Teow (`char_kway_teow_14x11.png`, `char_kway_teow_14x11.pdf`)
    6. Classic Lo Mein (`lo_mein_14x11.png`, `lo_mein_14x11.pdf`)
    7. Beef with Broccoli (`beef_broccoli_14x11.png`, `beef_broccoli_14x11.pdf`)
    8. Pepper Steak (`pepper_steak_14x11.png`, `pepper_steak_14x11.pdf`)
    9. Volcano Spare Ribs (`volcano_spare_ribs_14x11.png`, `volcano_spare_ribs_14x11.pdf`)
    10. Egg Foo Young (`egg_foo_young_14x11.png`, `egg_foo_young_14x11.pdf`)
    11. Shrimp Fried Rice (`shrimp_fried_rice_14x11.png`, `shrimp_fried_rice_14x11.pdf`)
    12. Crispy Mayonnaise Shrimp (`crispy_mayo_shrimp_14x11.png`, `crispy_mayo_shrimp_14x11.pdf`)
    13. Hot & Sour Soup (`hot_sour_soup_14x11.png`, `hot_sour_soup_14x11.pdf`)
    14. Beef Chow Fun (`beef_chow_fun_14x11.png`, `beef_chow_fun_14x11.pdf`)
    15. Signature Mee Siam (`mee_siam_14x11.png`, `mee_siam_14x11.pdf`)
    16. Sizzling Triple Delight (`sizzling_triple_delight_14x11.png`, `sizzling_triple_delight_14x11.pdf`)
    17. Panang Curry (`panang_curry_14x11.png`, `panang_curry_14x11.pdf`)
    18. Tofu Garlic Sauce (`tofu_garlic_sauce_14x11.png`, `tofu_garlic_sauce_14x11.pdf`)
    19. Black Bean Garlic Sauce (`black_bean_garlic_14x11.png`, `black_bean_garlic_14x11.pdf`)
  - Created unified 19-page master print booklet: `superasianwok_all_19_backlit_signs_14x11.pdf` (27 MB).

## [2026-10-09] - Update Site Menu Photography
### Changed
- Updated canonical culinary photography in `assets/` so the website menu displays the new garnish-free presentations:
  - Pad Thai (`assets/pad_thai_1785969400915.jpg`): Cilantro removed.
  - Roti Canai (`assets/roti_canai_1785969377008.jpg`): Cilantro and lime removed.
  - Sizzling Triple Delight (`assets/sizzling_triple_delight.jpg`): Cilantro removed.
  - Thai Iced Tea (`assets/thai_iced_tea_1785969425353.jpg`): Mint sprig removed.
  - Roti Banana (`assets/roti_banana_1785969474146.jpg`): Mint leaves removed.
- Validated all website UI tests and cart flows passing (100% success).

## [2026-10-08] - Dish Photography Garnish Removal & Poster Re-render
### Changed
- Removed cilantro garnish from **Classic Pad Thai** photography (`assets/pad_thai_no_cilantro.jpg`).
- Removed cilantro garnish and lime wedge from **Signature Roti Canai** photography (`assets/roti_canai_no_garnish.jpg`).
- Removed cilantro garnish from **Sizzling Triple Delight** photography (`assets/sizzling_triple_delight_no_cilantro.jpg`).
- Removed mint sprig garnish from **Authentic Thai Iced Tea** photography (`assets/thai_iced_tea_no_mint.jpg`).
- Removed mint leaves garnish from **Crispy Roti Banana** dessert photography (`assets/roti_banana_no_mint.jpg`).
- Updated `poster/poster_landscape_60x44.html` and `poster/poster.html` to reference the clean, garnish-free culinary photography.
- Re-executed the high-resolution poster rendering engine (`poster/render_poster.py`) to generate fresh master print files:
  - `dist/superasianwok_window_poster_60.25x44.25.png` (6025 × 4425 px, 18.4 MB)
  - `dist/superasianwok_window_poster_60.25x44.25.jpg` (6025 × 4425 px, 5.0 MB)
  - `dist/superasianwok_window_poster_60.25x44.25.pdf` (60.25" × 44.25", 26.6 MB)
  - `dist/poster_preview_60.25x44.25.jpg` (1600 × 1175 px)
  - `dist/superasianwok_opening_soon_poster_2400x3600.png` (2400 × 3600 px)
  - `dist/superasianwok_opening_soon_poster_24x36.pdf` (24" × 36", 16.2 MB)

## [2026-10-04] - Storefront Window Announcement Poster (60.25" x 44.25")
### Added
- Created custom large-format storefront window poster in `poster/` announcing **"OPENING SOON !!"**.
- Formatted to exact physical window size: **60.25 inches × 44.25 inches** (4338 × 3186 pt).
- Removed all operating hours.
- Added signature wok stir-fried dishes (**Smoky Beef Chow Fun** and **Sizzling Wok Triple Delight**) alongside Pad Thai, Roti Canai, Cheesesteak Spring Roll, Thai Iced Tea, and Roti Banana.
- Delivered as standalone master image files:
  - `dist/superasianwok_window_poster_60.25x44.25.png`: Master high-res image (6025 × 4425 px, 18.6 MB).
  - `dist/superasianwok_window_poster_60.25x44.25.jpg`: Master print JPEG (6025 × 4425 px, 5.1 MB).
  - `dist/superasianwok_window_poster_60.25x44.25.pdf`: Vector & raster commercial print PDF (60.25" × 44.25", 26.8 MB).
  - `dist/poster_preview_60.25x44.25.jpg`: Downscaled preview.

## [2026-09-01] - Complete Menu Photorealism & Drink Imagery Upgrades
### Added
- Researched luxury culinary beverage and dessert presentations and generated 7 photorealistic high-end images matching the obsidian dark aesthetic to replace all remaining stock geometric placeholders:
  - Dessert: Bassetts Ice Cream (artisanal scoops with gold flakes in matte black ceramic bowl).
  - Drinks: Chilled Craft Soda, Artisan Spring Water, Malaysian Iced Coffee (Kopi Peng), Fresh Watermelon Juice, Fresh Squeezed Lemonade, and Layered Iced Tea Lemonade.
- 100% of the entire Super Asian Wok menu repertoire now features bespoke luxury food photography.

## [2026-08-28] - Menu Visual Upgrades & AI Image Generation
### Added
- Researched culinary presentations and generated 13 ultra-luxury photorealistic food images for menu items previously using geometric placeholder icons:
  - All 11 Entrees: Pepper Steak, Thai Basil, Mango Entree, Egg Foo Young, Stir-Fried Broccoli, Black Bean Garlic, Sizzling Triple Delight, Kung Pao, Sweet & Sour Branzino, Pineapple Black Bean Garlic, and Homemade Tofu Garlic Sauce.
  - 2 Desserts: Crispy Fried Banana, Malaysian Peanut Pancake (Apam Balik).
- Added AGENTS.md, README.md, and CHANGELOG.md to track project conventions and evolution.

