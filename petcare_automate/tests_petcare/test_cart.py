from pages.actions.home_actions import HomeActions
from pages.actions.cart_actions import CartActions
from pages.login_page import LoginPage   

def test_cart(page):
    page.goto("http://127.0.0.1:5500/client/frontend/pages/login_page.html")

    login = LoginPage(page)
    home = HomeActions(page)
    cart = CartActions(page)

    # Login
    login.login("suji@gmail.com", "suji123")
    login.handle_popup()

    # Flow
    home.select_cat_food()
    home.select_product_and_add()

    cart.open_cart()

    assert cart.verify_product()