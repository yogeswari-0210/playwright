class GoCart :
    def __init__(self,page):
        self.page = page
        
        self.cart_button = "text=Cart"
        
    def cart_actions(self):
        self.page.click(self.cart_button)
        
        