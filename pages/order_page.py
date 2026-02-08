#import allure
from pages.base_page import BasePage
from locators.order_locators import OrderLocators
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from helper import OrderDataGenerator  
from curl import *

class OrdersPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.data_generator = OrderDataGenerator()

    #@allure.step("Кликнуть на логотип Яндекса")
    def click_on_logo_yandex(self):
        self.click_on_element(MainPageLocators.LOGO_YANDEX_LOCATOR)
        self.driver.switch_to.window(self.driver.window_handles[1])
        WebDriverWait(self.driver, 30, poll_frequency=0.1).until(
            lambda driver: page_dzen in driver.current_url or "Дзен" in driver.title)

    #@allure.step("Кликнуть на логотип «Самоката»")
    def click_on_logo_scooter(self):
        self.click_on_element(MainPageLocators.LOGO_SCOOTER_LOCATOR)
        WebDriverWait(self.driver, 20, poll_frequency=0.1).until(EC.url_contains(main_site))

    #@allure.step("Кликнуть по верхней кнопке Заказать")
    def click_top_button_order(self):
        self.click_on_element(MainPageLocators.TOP_BUTTON_ORDER_LOCATOR)
        WebDriverWait(self.driver, 20, poll_frequency=0.1).until(EC.url_to_be(order_page))

    #@allure.step("Кликнуть по нижней кнопке Заказать")
    def click_bottom_button_order(self):
        self.scroll_to_element(MainPageLocators.BOTTOM_BUTTON_ORDER_LOCATOR)
        self.click_on_element(MainPageLocators.BOTTOM_BUTTON_ORDER_LOCATOR)
        WebDriverWait(self.driver, 20, poll_frequency=0.1).until(EC.url_to_be(order_page))

   #@allure.step("Кликнуть по станции метро")
    def click_station(self, metro_station):
        locator = OrderLocators.STATION_METRO(metro_station)
        self.scroll_to_element(locator)
        self.click_on_element(locator)

    #@allure.step("для закрытия календаря")
    def close_calendar(self):
        try:
            self.driver.find_element(By.TAG_NAME, 'body').click()
        except:
            pass

       
    #@allure.step("Заполнить форму заказа (для кого первая часть формы)")
    def fill_order_form(self, name, surname, address, metro_locator, phone):
        self.send_keys_to_input(OrderLocators.NAME, name)
        self.send_keys_to_input(OrderLocators.SURNAME, surname)
        self.send_keys_to_input(OrderLocators.ADDRESS, address)
        self.click_on_element(OrderLocators.METRO)
        self.scroll_to_element(metro_locator)
        self.click_on_element(metro_locator) 
        self.send_keys_to_input(OrderLocators.PHONE, phone)
        self.click_on_element(OrderLocators.NEXT_BUTTON)


    #@allure.step("Заполнить форму заказа на сутки, цвет самоката черный (про аренду, вторая часть формы)")
    def fill_order_form_on_one_day(self, date, order_comment):
        self.wait_for_element(OrderLocators.DATE)
        self.click_on_element(OrderLocators.DATE)
        self.send_keys_to_input(OrderLocators.DATE, date)
        self.close_calendar()
        self.click_on_element(OrderLocators.RENTAL_PERIOD)
        self.scroll_to_element(OrderLocators.CHOICE_RENTAL_PERIOD_ONE_DAY)
        self.click_on_element(OrderLocators.CHOICE_RENTAL_PERIOD_ONE_DAY)
        self.click_on_element(OrderLocators.SCOOTER_COLOR_BLACK)
        self.send_keys_to_input(OrderLocators.COMMENT_FOR_THE_COURIER, order_comment)
        self.click_on_element(OrderLocators.ORDER_BUTTON)
        self.wait_for_element(OrderLocators.ORDER_WINDOW)
        self.click_on_element(OrderLocators.YES_BUTTON)
        self.wait_for_element(OrderLocators.SUCCESSFUL_ORDER)

        
    #@allure.step("Заполнить форму заказа на 5 суток, цвет самоката серый (про аренду)")
    def fill_order_form_on_five_day(self, date, order_comment):
        self.wait_for_element(OrderLocators.DATE)
        self.click_on_element(OrderLocators.DATE)
        self.send_keys_to_input(OrderLocators.DATE, date)
        self.close_calendar()
        self.click_on_element(OrderLocators.RENTAL_PERIOD)
        self.scroll_to_element(OrderLocators.CHOICE_RENTAL_PERIOD_FIVE_DAY)
        self.click_on_element(OrderLocators.CHOICE_RENTAL_PERIOD_FIVE_DAY)
        self.click_on_element(OrderLocators.SCOOTER_COLOR_GREY)
        self.send_keys_to_input(OrderLocators.COMMENT_FOR_THE_COURIER, order_comment)
        self.click_on_element(OrderLocators.ORDER_BUTTON)
        self.wait_for_element(OrderLocators.ORDER_WINDOW)
        self.click_on_element(OrderLocators.YES_BUTTON)
        self.wait_for_element(OrderLocators.SUCCESSFUL_ORDER)

