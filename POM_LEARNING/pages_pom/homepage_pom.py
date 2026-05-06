class Homepage:
    def __init__(self, page):
        self.page = page 
        
        self.shop_cat = self.page.get_by_role("link", name="Shop for Cats").first
        self.shop_food = self.page.get_by_role("link", name="Cat food").first

    def goto_cat_food(self):

        self.shop_cat.wait_for(state="visible")
        self.shop_cat.click()

        self.shop_food.wait_for(state="visible")
        self.shop_food.click()