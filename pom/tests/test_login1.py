import pytest
from pages.loginpage import LoginPage
from utils.read_json import get_test_data

test_data = get_test_data("data/credentials.json")

@pytest.mark.parametrize("user_credentials", test_data)
def test_login(page, user_credentials):
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login(
        user_credentials["email"],
        user_credentials["password"]
    )