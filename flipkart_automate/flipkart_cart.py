from playwright.sync_api import sync_playwright

def test_flipkart_add_to_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=150)
        context = browser.new_context()
        page = context.new_page()

        page .goto("https://www.flipkart.com/")
        