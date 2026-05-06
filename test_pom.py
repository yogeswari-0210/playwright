
from playwright.sync_api import Playwright
import json
import os 
import pytest
# json file
file_path = os.path.join("data","credentials.json") 
with open (file_path, 'r') as f :
    data = json.load(f)
    print(data)
    user_credentials_list = data['user_credentials']

@pytest.mark.parametrize("user_credentials",user_credentials_list)
def test_pom_practice(playwright:Playwright,user_credentials):
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://jolly-babka-2fe9ce.netlify.app/frontend/pages/login_page")
    page.fill('#email',user_credentials["email"])
    page.fill('#password',user_credentials['password'])
    page.click("text = Login")

    browser.close()
