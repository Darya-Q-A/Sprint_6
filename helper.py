from faker import Faker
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

    # Функция для генерации случайной даты в заданном диапазоне
    def random_date(self):
        time_delta = self.end_date - self.start_date
        random_days = random.randint(0, time_delta.days)  # Случайное количество дней
        return self.start_date + timedelta(days=random_days)

    # Выбор рандомной станции метро
    def get_random_metro(self):
        return random.choice(self.metro_stations)

    # Функция для генерации данных для заказа
    def generate_data_for_order(self, driver):
        # Выбор случайной станции метро
        metro_station = self.get_random_metro()

        # Находим элемент с выбранной станцией метро
        metro_element = self.find_metro(driver, metro_station)

        # Первая часть формы
        name = self.faker.first_name()
        surname = self.faker.last_name()
        address = self.faker.address().replace("\n", ", ")  # Убираем новые строки в адресе
        phone = self.faker.phone_number()

        # Вторая часть формы
        date = self.random_date()
        order_comment = random.choice(self.comment_for_courier)

        return name, surname, address, phone, date, order_comment
