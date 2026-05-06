from playwright.sync_api import Page, expect,sync_playwright
import time



def test_playwrightbase():
     with sync_playwright() as p:
          browser = p.chromium.launch(headless=False)
          context = browser.new_context()
          page = context.new_page()
          page.goto("https://www.youtube.com")

def test_playwrightshortcut(page:Page):

     page.goto("https://www.youtube.com")
     assert "YouTube" in page.title()

def test_corelocators(page:Page):
     page.goto("https://rahulshettyacademy.com/loginpagePractise/")
     page.get_by_label("Username:").fill("rahulshettyacademy")
     page.get_by_label("Password:").fill("Learning@830$3123")
     page.get_by_role("combobox").select_option("teach")
     page.locator("#terms").check()
     page.get_by_role("link" ,name= "terms and conditions").click()
     page.get_by_role("button", name="Sign In").click()
     expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

def test_firefoxBrowser(playwright:Playwright):
     firefoxBrowser = playwright.firefox
     browser = firefoxBrowser.launch(headless=False)
     context = browser.new_context()
     page = context.new_page()
     page.goto("https://rahulshettyacademy.com/loginpagePractise/")
     page.get_by_label("Username:").fill("rahulshettyacademy")
     page.get_by_label("Password:").fill("Learning@830$3123")
     page.get_by_role("combobox").select_option("teach")
     page.locator("#terms").check()
     page.get_by_role("link", name="terms and conditions").click()
     page.get_by_role("button", name="Sign In").click()
     # expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

