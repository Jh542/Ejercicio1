from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def iniciar_navegador():
    options = Options()

    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    return driver