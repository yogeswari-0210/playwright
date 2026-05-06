from playwright.sync_api import Page, expect
from pygments.lexers import email


def test_ui_validation(page:Page):
    #verify items are showing in cart after adding products
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    iphoneproduct = page.locator("app-card").filter(has_text="iphone X")
    iphoneproduct.get_by_role("button").click()
    nokiaproduct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaproduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)


def test_childWindowHandle(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as newPage_info:
        page.locator(".blinkingText").first.click()
        childpage = newPage_info.value
        text= childpage.locator(".red").text_content()
        print(text)
        words = text.split("at")
        email = words[1].strip().split(" ")[0]
        print(email)
        assert email == "mentor@rahulshettyacademy.com"






from playwright.sync_api import Page, expect
from pygments.lexers import email


def test_UIValidationDynamicScript(page:Page):
    #verify items are showing in cart after adding products
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    iphoneproduct = page.locator("app-card").filter(has_text="iphone X")
    iphoneproduct.get_by_role("button").click()
    nokiaproduct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaproduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)


def test_childWindowHandle(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as newPage_info:
        page.locator(".blinkingText").first.click()
        childpage = newPage_info.value
        text= childpage.locator(".red").text_content()
        print(text)
        words = text.split("at")
        email = words[1].strip().split(" ")[0]
        print(email)
        assert email == "mentor@rahulshettyacademy.com"






