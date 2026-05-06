from  login_actions import LoginActions

def test_login(page):

    login = LoginActions(page)

    login.navigate()
    login.login("test@gmail.com", "123456")