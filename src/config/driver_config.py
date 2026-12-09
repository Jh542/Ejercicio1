import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def iniciar_navegador():
    options = Options()
    headless = os.getenv("HEADLESS", "false").strip().lower() == "true"

    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")
        
    driver = webdriver.Chrome(options=options)

    return driver