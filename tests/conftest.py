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
    #browser = webdriver.Edge() #альтернатива для Edge (на случай проблем)
    browser.get(main_site)
    yield browser
    browser.quit()