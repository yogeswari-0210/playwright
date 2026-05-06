from playwright.sync_api import Page
from login_locators import LoginLocators

class LoginActions:

    def __init__(self, page: Page):
        self.page = page

    def navigate(self):
        self.page.goto("http://127.0.0.1:5500/client/frontend/pages/login_page.html")

    def fill(self, locator, value):
        self.page.locator(locator).fill(value)

    def click(self, locator):
        self.page.locator(locator).click()

    def login(self, email, password):
        self.fill(LoginLocators.EMAIL, email)
        self.fill(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.LOGIN_BUTTON)