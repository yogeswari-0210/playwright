from pages.locators.cart_locators import CartLocators

class CartActions:
    def __init__(self, page):
        self.page = page

    def open_cart(self):
        self.page.click(CartLocators.CART_BTN)

    def verify_product(self):
        return self.page.locator(CartLocators.PRODUCT_NAME).is_visible()