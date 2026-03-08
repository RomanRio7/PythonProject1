import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base


class Cart_Page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    confirm_order = '//*[@id="basket_items_list"]/div[2]/div[1]/div[2]/div[2]/a'
    order_text = '//*[@id="simple_order_form"]/div[1]'
    address = '//*[@id="simple_order_form_ADDRESS"]'
    confirm_order2 = '//*[@id="simple_order_form"]/div[5]/div[2]/button'

    # Getters
    def get_confirm_order(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.confirm_order)))

    def get_order_word(self):
        return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.order_text)))

    def get_address(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.address)))

    def get_confirm_order2(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.confirm_order2)))

    # Actions
    def click_confirm_order(self):
        self.get_confirm_order().click()
        print("Click Confirm Order")

    def send_address(self):
        self.get_address().send_keys('test address')
        print("Send Address Value")

    def click_confirm_order2(self):
        self.get_confirm_order2().click()
        print("Click Confirm Order")

    # Methods
    def cart_confirm_order(self):
        self.get_current_url()
        self.click_confirm_order()
        self.assert_word(self.get_order_word(), 'Оформление заказа')
        self.send_address()
        self.click_confirm_order2()
        time.sleep(10)
        self.assert_url('https://xn--80aajipaiffwi9be7b.xn--p1ai/personal/cart/')
        self.get_screenshot()