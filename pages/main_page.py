from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from base.base_class import Base


class Main_Page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    catalog = '//*[@id="mainMenu"]/ul/li[2]/a'
    vitazh = '//*[@id="mainMenu"]/ul/li[2]/ul/li[1]'
    catalog_word = '//*[@id="pagetitle"]'

    # Getters
    def get_catalog(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.catalog)))

    def get_vitazh(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.vitazh)))

    def get_catalog_word(self):
        return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.catalog_word)))

    # Actions
    def open_catalog(self):
        actions = ActionChains(self.driver)
        actions.move_to_element(self.get_catalog()).perform()
        print("Open catalog")

    def click_vitazh(self):
        self.get_vitazh().click()
        print("Click vitazh")

    # Methods
    def catalog_technika(self):
        self.get_current_url()
        self.open_catalog()
        self.click_vitazh()
        self.assert_word(self.get_catalog_word(), 'Вытяжки')