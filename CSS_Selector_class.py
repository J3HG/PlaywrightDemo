#Se recomienda utilizar los otros localizadores para mayor flexibilidad y eficacia, sin embargo, los
#CSS Selectors también son útiles y existen los siguientes tipos:
# Tagname
# Classname
# ID
# Attribute/Value

from playwright.sync_api import sync_playwright

with sync_playwright() as playwright_var:
    #Launch a browser
    browser = playwright_var.chromium.launch(headless=False, slow_mo=1000)
    #Create a new page
    page = browser.new_page()
    #Visit the PLAYWRIGHT website
    page.goto("https://bootswatch.com/brite/")

    #TAGNAME SELECTOR
    #page.locator("cass=tag")
    page.locator("css=h1").highlight()
    #No es necesario escribir CSS, porque playwroght ya lo detecta en automático
    page.locator("css=footer").highlight()
    #También se puede acceder a elementos específicos con un CSS más específico
    page.locator("css=body").highlight()

    #CLASS SELECTOR
    #Para este selector, se utilizará la siguiente sintaxis
    #page.locator(Tagname.classname)
    page.locator("button.btn-outline-success").highlight()

    #ID NAME
    #page.locator("Tagname#ID")
    page.locator("button#btnGroupDrop1").highlight()

    #ATTRIBUTE/VALUE SELECTOR
    #page.locator(Tagname[attribute])
    page.locator("input[readonly]").highlight()
    # page.locator(Tagname[value = 'value'])
    page.locator("input[value='correct value']").highlight()