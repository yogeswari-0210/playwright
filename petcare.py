from playwright.sync_api import Playwright


def test_petcare(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://jolly-babka-2fe9ce.netlify.app/frontend/pages/login_page")
    page.locator("#email").fill("supriyasr411@gmail.com")
    page.locator("#password").fill("123456")
    page.get_by_role("button",name="Login").click()
    
