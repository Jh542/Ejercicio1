from selenium.webdriver.common.by import By

class TestABExamplePage:
    #Elementos
    LINK_ABTESTING = (By.LINK_TEXT, "A/B Testing")
    

    def __init__(self, driver):
        self.driver = driver
        
    #Acciones
    def click_link(self):
        self.driver.find_element(*self.LINK_ABTESTING).click()


    #Acciones en conjunto
    def link(self):
        self.click_link()