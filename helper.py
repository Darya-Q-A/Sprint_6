from faker import Faker
import re
import random
from datetime import datetime, timedelta
from selenium.webdriver.common.by import By


class OrderDataGenerator:
    def __init__(self):
        self.faker = Faker('ru_RU')
        self.metro_stations = ['Курская', 'Митино', 'Таганская', 'Баррикадная']  # для рандома станции метро
        self.comment_for_courier = ['Улыбнись', 'Не ной']
        self.start_date = datetime(2026, 1, 1)
        self.end_date = datetime(2027, 1, 1)

    def sanitize_phone(self, phone): 
        sanitized_phone = re.sub(r'[^0-9]', '', phone) # для генерации номера телефона (оставляем только цифры)
        return sanitized_phone
    
    def sanitize_address(self, address, max_length=45):
        sanitized_address = re.sub(r'[^А-Яа-я0-9, ]', '', address)  # для генерации адреса (оставляем русские буквы, числа)
        sanitized_address = sanitized_address[:max_length]
        return sanitized_address

    # Функция для генерации случайной даты в заданном диапазоне
    def random_date(self):
        time_delta = self.end_date - self.start_date
        random_days = random.randint(0, time_delta.days)
        date = self.start_date + timedelta(days=random_days)
        return date.strftime("%d.%m.%Y")

    # Выбор рандомной станции метро
    def get_random_metro(self):
        return random.choice(self.metro_stations)

    # Функция для генерации данных для заказа
    def generate_data_for_order(self):
        # Рандом станции метро
        metro_station = self.get_random_metro()

        # Получаем локатор для выбранной станции метро
        metro_locator = self.STATION_METRO(metro_station)

        # Первая часть формы
        name = self.faker.first_name()
        surname = self.faker.last_name()
        address = self.sanitize_address(self.faker.address().replace("\n", ", "))[:40]  # Убираем новые строки в адресе
        phone = self.sanitize_phone(self.faker.phone_number())

        # Вторая часть формы
        date = self.random_date()
        order_comment = random.choice(self.comment_for_courier)

        return name, surname, address, metro_locator, phone, date, order_comment

    # Функция для поиска элемента с нужной станцией метро
    @staticmethod
    def STATION_METRO(metro_station):
        return (By.XPATH, f"//div[@class='Order_Text__2broi' and text()='{metro_station}']")
