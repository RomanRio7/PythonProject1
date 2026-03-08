from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base
import time
class Catalog_Page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    filter_price = '/html/body/div[3]/div[2]/div[1]/div/form[2]/div[2]/div[2]/div[1]/label/span'
    filter_tip_ustanovki = '/html/body/div[3]/div[2]/div[1]/div/form[2]/div[4]/div[2]/div[1]/label/span'
    filter_tip_vitazh = '/html/body/div[3]/div[2]/div[1]/div/form[2]/div[5]/div[2]/div[3]/label/span'
    button_set_filter = '//input[@id="set_filter"]'
    button_add_basket = '/html/body/div[3]/div[2]/div[2]/div[2]/div[3]/div[1]/div[2]/div/div/div[6]/a'
    button_basket = '//*[@id="alexModalInfo"]/div/div[3]/a'
    tovar = '/html/body/div[3]/div[2]/div[2]/div[2]/div[3]/div[1]/div[2]/div/div'
    cart_word = '//*[@id="pagetitle"]'

    # Getters
    def get_filter_price(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filter_price)))

    def get_filter_tip_ustanovki(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filter_tip_ustanovki)))

    def get_filter_tip_vitazh(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filter_tip_vitazh)))

    def get_button_set_filter(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_set_filter)))

    def get_button_add_basket(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_add_basket)))

    def get_button_basket(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_basket)))

    def get_tovar(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.tovar)))

    def get_cart_word(self):
        return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.cart_word)))

    # Actions
    def click_filter_price(self):
        self.get_filter_price().click()
        print("Click Filter 1")

    def click_filter_tip_ustanovki(self):
        self.get_filter_tip_ustanovki().click()
        print("Click Filter 2")

    def click_filter_tip_vitazh(self):
        self.get_filter_tip_vitazh().click()
        print("Click Filter 3")

    def click_button_set_filter(self):
        self.get_button_set_filter().click()
        print("Click Button Set Filter")

    def open_tovar(self):
        actions = ActionChains(self.driver)
        actions.move_to_element(self.get_tovar()).perform()
        print("Open tovar")

    def click_button_add_basket(self):
        self.get_button_add_basket().click()
        print("Click Button Add Basket")

    def click_button_basket(self):
        self.get_button_basket().click()
        print("Click Button Basket")

    # Methods
    def select_product(self):
        self.get_current_url()
        self.click_filter_price()
        self.click_filter_tip_ustanovki()
        self.click_filter_tip_vitazh()
        time.sleep(2)
        self.click_button_set_filter()
        self.open_tovar()
        self.click_button_add_basket()
        self.click_button_basket()
        self.assert_word(self.get_cart_word(), 'Моя корзина')