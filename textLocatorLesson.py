from playwright.sync_api import sync_playwright

with sync_playwright() as playwright_var:
    #Launch a browser
    browser = playwright_var.chromium.launch(headless=False, slow_mo=1000)
    #Create a new page
    page = browser.new_page()
    #Visit the PLAYWRIGHT website
    page.goto("https://bootswatch.com/brite/")

    #Se van a utilizar localizadores para identificar los distintos elementos que contengan textos
    page.get_by_text("with muted text").highlight()

    #Se pueden identificar botones con el texto que contienen
    btnByText = page.get_by_text("Small button")
    #Y se pueden hacer acciones con estos objetos
    btnByText.highlight()
    btnByText.click()

    #También podemos seleccionar texto como tal
    page.get_by_text("Middle").highlight()

    #Y podemos seleccionar elementos por parte del texto que tienen, es decir, por una palabra de todo el párrafo
    #Con esta instrucción vamos a seleccionar todo el texto o elemento que contenga ese texto
    page.get_by_text("fine print").highlight()

    #Incluso puede seleccionar nada si agregamos esta instrucción al comando anterior
    #Y esto no selecciona nada porque el localizador va a buscar el elemento que contenga ese texto exacto,
    #pero como el elemento completo contiene más texto, entonces no va a encontrar dicho elemento
    page.get_by_text("fine print", exact=True).highlight()

    #Sin embargo, este código puede ser útil para encontrar textos precisos, tal como:
    page.get_by_text("attr", exact=False).highlight()

    #GET_BY_ALT_TEXT para localizar imágenes
    #Este link se va a abrir sobre la misma pestaña donde estábamos trabajando, por ende si necesitamos regresar a la página anterior, tendremos que volverla a abrir
    page.goto("https://unsplash.com")

    img = page.get_by_alt_text("Las burbujas flotan en el aire con un fondo borroso.")
    img.highlight()
    img.click()

    #Regresando a la página anterior
    page.goto("https://bootswatch.com/brite/")

    #GET_BY_TITLE con este localizador vamos a identificar a los elementos por su atributo de título (title)

    page.get_by_title("attribute").highlight()
    page.get_by_title("Source Title").highlight()
