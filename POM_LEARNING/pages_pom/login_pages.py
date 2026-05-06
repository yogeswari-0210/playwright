
class Login_Page:
    def __init__(self,page):
        self.page = page    
        self.Login_btn = "text=Login"
        self.email = "#email"
        self.password = "#password"
        self.submit_button = "button[type='submit']"
        self.popup = "text=ok"
    
    #actions for home page
    def login(self,email,password):
        
        self.page.click(self.Login_btn)
        self.page.fill(self.email,email)
        self.page.fill(self.password,password)
        self.page.click(self.submit_button)
    
    def handle_popup(self):
        try:
            self.page.wait_for_selector("text=OK", timeout=5000)
            self.page.click("text=OK")
        except:
            print("Popup not appeared")
     