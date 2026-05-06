


from pytest_bdd import scenarios, given, when, then, parsers

# link feature file
scenarios("../features/login.feature")


@given("user is on login page")
def open_login(page):
    page.goto("https://example.com/login")


@when(parsers.parse('user enters email "{email}" and password "{password}"'))
def enter_credentials(page, email, password):
    page.fill("#email", email)
    page.fill("#password", password)


@when("clicks login button")
def click_login(page):
    page.get_by_role("button", name="Login").click()


@then("user should see dashboard")
def verify_login(page):
    assert "dashboard" in page.url