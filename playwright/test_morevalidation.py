import time

from playwright.sync_api import Page,expect

#hide display palaceholder
def test_UIChecks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_role("textbox", name="Hide/Show Example")).to_be_visible()
    page.locator("#hide-textbox").click()
    expect(page.get_by_role("textbox", name="Hide/Show Example")).to_be_hidden()
   # dialog box pop up handling
    page.on("dialog",lambda  dialog:dialog.accept())
    page.get_by_role("button",name="Confirm").click()


    #frames
    frame = page.frame_locator("#courses-iframe")
    frame.get_by_role("link",name="All Access plan").click()
    expect(frame.locator("body")).to_contain_text("Happy Subscibers!")


def test_tableValidationcheck(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for  index  in range (page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
            colvalue = index;
            print(f"price and column {colvalue}")
            break
    row= page.locator("tr").filter(has_text="Rice")
    expect(row.locator("td").nth(colvalue)).to_contain_text("37")





def test_UIcheckhover(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.get_by_role("button", name="Mouse Hover").hover()
    page.get_by_role("link",name="Top").click()
