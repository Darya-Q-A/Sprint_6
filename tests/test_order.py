import allure
import pytest
from locators.order_locators import OrderLocators
from pages.order_page import OrdersPage
from faker import Faker
from curl import *
from helper import *

class TestOrder:
    
    @allure.title("Тест открытия вкладки с сайтом Дзена")
    @allure.description("Открывается новая вкладка с главной страницей Дзена")
    def test_click_on_logo_yandex(self, driver):
        order_page = OrdersPage(driver)
        order_page.click_on_logo_yandex(page_dzen)
        assert page_dzen in driver.current_url 

    @allure.title("Тест открытия главной страницы Самоката")
    @allure.description("Клик на логотип самоката возвращает на главную страницу")
    def test_click_on_logo_scooter(self, driver):
        order_page = OrdersPage(driver)
        order_page.click_top_button_order()
        order_page.click_on_logo_scooter(main_site)
        assert main_site in driver.current_url

    @allure.title("Тест заказа самоката")
    @allure.description("Параметризованный тест через разные кнопки Заказать с разными данными")
    @pytest.mark.parametrize("button_for_order, fill_order", [
        (OrdersPage.click_top_button_order, "fill_order_form_on_one_day"), 
        (OrdersPage.click_bottom_button_order, "fill_order_form_on_five_day")])

    def test_order_scooter(self, driver, button_for_order, fill_order):
        order_page = OrdersPage(driver)
        button_for_order(order_page)
        name, surname, address, metro_station, phone, date, order_comment = order_page.data_generator.generate_data_for_order() #генерация тестовые данные
        metro_locator = OrderLocators.STATION_METRO(metro_station) #генерация локатора для станции метро (метод берет из order_locators)
        order_page.fill_order_form(name, surname, address, metro_locator, phone)
        getattr(order_page, fill_order)(date, order_comment)
        success_element = order_page.wait_for_window_of_order()
        assert success_element is not None and success_element.is_displayed()

