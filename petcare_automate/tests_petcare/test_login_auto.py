
from actions.login_page_actions import homepage

def  test_login(page):
    page.goto("https://jolly-babka-2fe9ce.netlify.app/frontend/pages/login_page")

    home = homepage(page )

    home.login("supriyasr411@gmail.com","123456")















