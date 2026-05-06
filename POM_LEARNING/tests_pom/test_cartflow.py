
import pytest
from playwright.sync_api import sync_playwright

from pages_pom.login_pages import Login_Page
from pages_pom.homepage_pom import Homepage
from pages_pom.cart_pom import GoCart
from utilis.json_reader import read_json

data = read_json()
users = data["users"]

@pytest.mark.parametrize("user", users)
def test_cart_flow(user):
    
    email = user["email"]
    password = user["password"]

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Open app
            page.goto("http://127.0.0.1:5500/client/frontend/pages/login_page.html")

            # Login
            login_page = Login_Page(page)
            login_page.login(email, password)
            login_page.handle_popup()

            # Validate login
            page.wait_for_url("http://127.0.0.1:5500/client/index.html")
            assert "index.html" in page.url

            # Navigate
            home_page = Homepage(page)
            home_page.goto_cat_food()

            # Open cart
            cart_page = GoCart(page)
            cart_page.cart_actions()

            # Validate cart
            
            assert "card" in page.url

        finally:
            browser.close()