
from locators.login_page  import homepageLocators

class homepage :
    def __init__(self,page ):
        self.page = page 

    def login(self, email,password):
        self.page.locator("#email").fill(email)
        self.page.locator("#password").fill(password)
        self.page.locator("text=Login").click()
