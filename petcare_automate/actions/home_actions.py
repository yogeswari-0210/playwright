from pages.locators.home_locators import HomeLocators

class HomeActions:
    def __init__(self, page):
        self.page = page

    def select_cat_food(self):
        self.page.click(HomeLocators.SHOP_CATS)
        self.page.click(HomeLocators.CAT_FOOD)

    def select_product_and_add(self):
        self.page.click(HomeLocators.PRODUCT)
        self.page.click(HomeLocators.ADD_TO_CART)