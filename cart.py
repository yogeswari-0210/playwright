from playwright.sync_api import sync_playwright 



def test_cart ():
    with sync_playwright () as p :
        browser = p.chromium.launch(headless = False , slow_mo=200)
        page = browser.new_page()
        page.goto("http://127.0.0.1:5500/client/frontend/pages/login_page.html")

        page.click("text=Login")
        page.fill ("#email","suji@gmail.com")
        page.fill("#password","suji123")
        page.click("button[type= 'submit']")
        try:
            page.wait_for_selector("text=OK", timeout=3000)
            page.click("text=OK")
        except:
            print("Popup not appeared")
       
        page.click("text=Shop for cats")
        page .click("text=Cat food")
        page .click("text=Cat food")
     
        page.click ("text=Cart")
        
         # Popup
        try:
            page.wait_for_selector("text=OK", timeout=3000)
            page.click("text=OK")
        except:
            print("Popup not appeared")
     

        browser.close()