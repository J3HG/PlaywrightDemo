from playwright.sync_api import sync_playwright

with sync_playwright() as playwright_var:
    #Launch a browser
    browser = playwright_var.chromium.launch(headless=False, slow_mo=500)
    #Create a new page
    page = browser.new_page()
    #Visit the PLAYWRIGHT website
    page.goto("https://playwright.dev/python")

    #Locating an "link element" by its text, a link text is a text that leads you to another webpage
    #Get by locator
    docs_button = page.get_by_role('link', name="Docs")
    #Clicking the founded element
    docs_button.click()

    #Going deeper to the get_by_role selector
    #Getting a header text
    heading = page.get_by_role('heading', name="Heading 2")

    #Getting the URL
    print(page.url)
    #Closing the browser
    browser.close()

    #This code can be runned into the command window step by step and interactively