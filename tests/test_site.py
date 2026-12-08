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
        page.wait_for_load_state("load")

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

        # 4. Verify MenuSifu handoff state
        assert page.locator(".order-link").count() >= 2, "Expected MenuSifu order links"
        assert (
            page.locator("#menu-order-note").text_content()
            == "Online ordering coming soon through MenuSifu."
        )
        assert page.locator(".order-link-unavailable").count() >= 2, (
            "Order links should be unavailable until the URL is configured"
        )
        assert page.locator(".add-to-cart-btn").count() == 0, (
            "Custom cart controls should not be present"
        )
        print("✓ MenuSifu hybrid handoff state verified.")

        # 5. Verify category filtering still works
        page.locator('[data-category="drinks"]').click()
        page.wait_for_function("document.querySelectorAll('.menu-card').length === 8")
        assert page.locator(".menu-card").count() == 8, "Expected 8 drink items"
        print("✓ Menu category filtering remains functional.")

        browser.close()


if __name__ == "__main__":
    test_takeaway_site()
    print("---------------------------------------")
    print("ALL TESTS PASSED SUCCESSFULLY! (100% SUCCESS)")
