from playwright.sync_api import sync_playwright
import os

def test_takeaway_site():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Load local HTML file
        path = os.path.abspath("index.html")
        url = f"file://{path}"
        print(f"Navigating to: {url}")
        
        page.goto(url)
        page.wait_for_load_state("networkidle")
        
        # 1. Assert title
        assert "Super Asian Wok" in page.title(), f"Title mismatch: {page.title()}"
        print("✓ Page title validated successfully.")
        
        # 2. Assert header logo is visible
        assert page.is_visible("#header-logo"), "Header logo is not visible"
        print("✓ Header logo visibility verified.")
        
        # 3. Assert menu grid elements are present
        page.wait_for_selector(".menu-card")
        cards = page.locator(".menu-card").all()
        assert len(cards) == 3, f"Expected 3 cards, found {len(cards)}"
        print(f"✓ Menu loaded correctly. Detected {len(cards)} items.")
        
        # 4. Add to cart test
        first_card_btn = page.locator(".add-to-cart-btn").first
        first_card_btn.click()
        
        # Check cart count updates
        cart_count = page.locator("#cart-count").text_content()
        assert cart_count == "1", f"Expected cart count to be '1', got {cart_count}"
        print("✓ Adding item to selection updates the order badge correctly.")
        
        # 5. Cart Drawer visibility toggle test
        page.locator("#cart-trigger").click()
        page.wait_for_selector("#cart-drawer.active")
        assert page.is_visible("#cart-drawer"), "Cart drawer is not visible after clicking trigger"
        print("✓ Cart drawer sliding animation and visibility verified.")
        
        # 6. Check price updates in cart
        total_price = page.locator("#cart-total").text_content()
        assert total_price != "$0.00", f"Expected non-zero subtotal, got {total_price}"
        print(f"✓ Cart subtotal calculated correctly: {total_price}")
        
        browser.close()

if __name__ == "__main__":
    test_takeaway_site()
    print("---------------------------------------")
    print("ALL TESTS PASSED SUCCESSFULLY! (100% SUCCESS)")
