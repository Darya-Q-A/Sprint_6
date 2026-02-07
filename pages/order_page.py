#import allure
from pages.base_page import BasePage
from locators.order_locators import OrderLocators
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helper import *
from curl import *
from helper import *

class OrdersPage(BasePage):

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
       
    #@allure.step("Заполнить форму заказа (для кого)")
    def fill_order_form(self, name, surname, address, metro_station, phone):
        self.send_keys_to_input(OrderLocators.NAME, name)
        self.send_keys_to_input(OrderLocators.SURNAME, surname)
        self.send_keys_to_input(OrderLocators.ADDRESS, address)
        self.click_on_element(OrderLocators.METRO)
        self.click_station(metro_station) 
        self.send_keys_to_input(OrderLocators.PHONE, phone)
        self.click_on_element(OrderLocators.NEXT_BUTTON)

    #@allure.step("Заполнить форму заказа на сутки (про аренду)")
    def fill_order_form(self, date, order_comment):
        self.send_keys_to_input(OrderLocators.DATE, date)
        self.click_on_element(OrderLocators.RENTAL_PERIOD)
        self.click_on_element(OrderLocators.CHOICE_RENTAL_PERIOD_ONE_DAY)
        self.click_on_element(OrderLocators.SCOOTER_COLOR_BLACK)
        self.send_keys_to_input(OrderLocators.COMMENT_FOR_THE_COURIER, order_comment)
        self.click_on_element(OrderLocators.ORDER_BUTTON)

    #@allure.step("Заполнить форму заказа на 5 суток (про аренду)")
    def fill_order_form(self, date, order_comment):
        self.send_keys_to_input(OrderLocators.DATE, date)
        self.click_on_element(OrderLocators.RENTAL_PERIOD)
        self.click_on_element(OrderLocators.CHOICE_RENTAL_PERIOD_FIVE_DAY)
        self.click_on_element(OrderLocators.SCOOTER_COLOR_GREY)
        self.send_keys_to_input(OrderLocators.COMMENT_FOR_THE_COURIER, order_comment)
        self.click_on_element(OrderLocators.ORDER_BUTTON)
        self.wait_for_element(OrderLocators.ORDER_WINDOW)

