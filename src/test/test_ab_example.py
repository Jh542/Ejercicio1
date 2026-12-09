import time

#from pages import test_ab_example_page
from src.config.driver_config import iniciar_navegador
from src.pages.test_ab_example_page import TestABExamplePage


def test_ab_example():
    driver = iniciar_navegador()
    test_ab_example_page = TestABExamplePage(driver) #inicializa la pagina de inicio de sesion

    try:
        driver.get("https://the-internet.herokuapp.com/")
        time.sleep(3)

        test_ab_example_page.link()
        time.sleep(3)
        #assert.assertequalsdriver.cssSelector("div[class='login-container'] h3").getText(),"A/B Test Variation 1" 
        assert "The Internet" in driver.title #find_element("div[class='example'] h3").getText()
        time.sleep(3)


    finally:
        driver.quit()