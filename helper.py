from faker import Faker
import re
import random
from datetime import datetime, timedelta

class OrderDataGenerator:
    def __init__(self):
        self.faker = Faker('ru_RU')
        self.metro_stations = ['Курская', 'Митино', 'Таганская', 'Баррикадная']
        self.comment_for_courier = ['Улыбнись', 'Не ной']
        self.start_date = datetime(2026, 1, 1)
        self.end_date = datetime(2027, 1, 1)

    def sanitize_phone(self, phone): 
        sanitized_phone = re.sub(r'[^0-9]', '', phone)
        return sanitized_phone
    
    def sanitize_address(self, address, max_length=45):
        sanitized_address = re.sub(r'[^А-Яа-я0-9, ]', '', address)
        sanitized_address = sanitized_address[:max_length]
        return sanitized_address

    def random_date(self):
        time_delta = self.end_date - self.start_date
        random_days = random.randint(0, time_delta.days)
        date = self.start_date + timedelta(days=random_days)
        return date.strftime("%d.%m.%Y")

    def get_random_metro(self):
        return random.choice(self.metro_stations)

    def generate_data_for_order(self):
        # Первая часть формы
        name = self.faker.first_name()
        surname = self.faker.last_name()
        address = self.sanitize_address(self.faker.address().replace("\n", ", "))[:40]
        phone = self.sanitize_phone(self.faker.phone_number())

        metro_station = self.get_random_metro()

        # Вторая часть формы
        date = self.random_date()
        order_comment = random.choice(self.comment_for_courier)

        return name, surname, address, metro_station, phone, date, order_comment