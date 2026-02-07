#import allure
import pytest
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.order_locators import OrderLocators
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from pages.order_page import OrdersPage
from curl import *
from helper import *

'''#@allure.title("Тест открытия вкладки с сайтом Дзена")
def test_click_on_logo_yandex(driver: WebDriver):
    order_page = OrdersPage(driver)
    order_page.click_on_logo_yandex()
    assert page_dzen in driver.current_url or "Дзен" in driver.title

#@allure.title("Тест открытия вкладки с сайтом Самоката")
def test_click_on_logo_scooter(driver):
    order_page = OrdersPage(driver)
    order_page.click_top_button_order()
    order_page.click_on_logo_scooter()
    assert driver.current_url == main_site'''

@pytest.mark.parametrize("button_for_order, fill_order", [
    (OrdersPage.click_top_button_order, "fill_order_form_on_one_day"), 
    (OrdersPage.click_bottom_button_order, "fill_order_form_on_five_day")])

def test_order_scooter(driver, button_for_order, fill_order):
    order_page = OrdersPage(driver)
    button_for_order(order_page)
    name, surname, address, metro_locator, phone, date, order_comment = order_page.data_generator.generate_data_for_order()
    order_page.fill_order_form(name, surname, address, metro_locator, phone)
    getattr(order_page, fill_order)(date, order_comment)
    return WebDriverWait(driver, 20).until(EC.visibility_of_element_located(OrderLocators.ORDER_WINDOW))
