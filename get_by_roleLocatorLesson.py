from playwright.sync_api import sync_playwright

with sync_playwright() as playwright_var:
    #Launch a browser
    browser = playwright_var.chromium.launch(headless=False, slow_mo=1000)
    #Create a new page
    page = browser.new_page()
    #Visit the PLAYWRIGHT website
    page.goto("https://bootswatch.com/brite/")
    #Existen diferentes tipos de roles, los cuales se pueden ver en la documentación oficial, sin embargo veremos los más comunes
    #Button
    button = page.get_by_role('button', name='Default button')
    button.click()
    button.highlight()
    heading = page.get_by_role('heading', name="Heading 2")
    heading.highlight()
    radioBtn = page.get_by_role(role= "radio", name="Option one is this and that—be sure to include why it's great")
    radioBtn.click()
    checkbox = page.get_by_role(role="checkbox", name="Default checkbox")
    checkbox.check()

    #text input
    email_input = page.get_by_label("Email address")
    email_input.highlight()

    #text input by placeholder
    email_placeholder = page.get_by_label("Enter email")
    email_placeholder.highlight()
    #Getting the URL
    print(page.url)
    #Closing the browser
    browser.close()