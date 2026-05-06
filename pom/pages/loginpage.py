class LoginPage:
    def __init__(self, page):
        self.page = page
        self.email = '#email'
        self.password = '#password'
        self.login_btn = "text=Login"

    def navigate(self):
        self.page.goto("https://jolly-babka-2fe9ce.netlify.app/frontend/pages/login_page")

    def login(self, email, password):
        self.page.fill(self.email, email)
        self.page.fill(self.password, password)
        self.page.click(self.login_btn)