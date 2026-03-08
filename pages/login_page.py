from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Login_Page(Base):

    url = 'https://xn--80aajipaiffwi9be7b.xn--p1ai/login/?backurl=/'

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    user_name = '//input[@name="USER_LOGIN"]'
    password = '//input[@name="USER_PASSWORD"]'
    button_login = '//input[@name="Login"]'
    main_word = '/html/body/div[3]/div[3]/section[2]/div[1]'


    # Getters
    def get_user_name(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.user_name)))

    def get_password(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.password)))

    def get_button_login(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_login)))

    def get_main_word(self):
        return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.main_word)))

    # Actions
    def input_user_name(self, user_name):
        self.get_user_name().send_keys(user_name)
        print("Input user name")

    def input_password(self, password):
        self.get_password().send_keys(password)
        print("Input password")

    def input_button_login(self):
        self.get_button_login().click()
        print("Click Login Button")

    # Methods
    def authorization(self):
        self.driver.get(self.url)
        self.get_current_url()
        self.input_user_name('roman_sarsengaliyev@mail.ru')
        self.input_password('qwerty123')
        self.input_button_login()
        self.assert_word(self.get_main_word(), 'Преимущества')