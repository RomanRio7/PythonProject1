import time

from selenium import webdriver

from pages.cart_page import Cart_Page
from pages.catalog_page import Catalog_Page
from pages.login_page import Login_Page
from selenium.webdriver import ActionChains, Keys
from pages.main_page import Main_Page


def test_by_product():
    driver = webdriver.Chrome()

    print("Start Test")
    login = Login_Page(driver)
    login.authorization()

    mp = Main_Page(driver)
    mp.catalog_technika()

    cp = Catalog_Page(driver)
    cp.select_product()

    cart = Cart_Page(driver)
    cart.cart_confirm_order()

    time.sleep(2)
    print("Finish Test")

    driver.close()