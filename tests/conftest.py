import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By

from curl import *

# фикстура настройки браузера
@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--width=1000")
    options.add_argument("--height=900")
    #options.headless = True
    browser = webdriver.Firefox(options=options)
    #browser = webdriver.Edge() #это на случай, если у вас тоже после вопроса о желании заказать нет модального окна об успешном заказе
    browser.get(main_site)
   
    #закрываем окно с печеньками
    try:
        Window_COOKIE = (By.ID, "rcc-confirm-button") # кнопка "да,все привыкли" в окне про печеньки
        WebDriverWait(browser, 10).until(EC.element_to_be_clickable(Window_COOKIE)).click()
        print("Окно с куками закрыто!")
    except Exception as e:
        print(f"Ошибка при закрытии окна с куками: {e}")

    yield browser
    browser.quit()