from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGO_SCOOTER_LOCATOR = (By.CLASS_NAME, 'Header_LogoScooter__3lsAR') #логотип самоката
    LOGO_YANDEX_LOCATOR = (By.CLASS_NAME, 'Header_LogoYandex__3TSOI') #логотип яндекса
    #верхняя кнопка заказать
    TOP_BUTTON_ORDER_LOCATOR = (By.CSS_SELECTOR, '.Header_Header__214zg button.Button_Button__ra12g')
    #нижняя кнопка заказать
    BOTTOM_BUTTON_ORDER_LOCATOR = (By.CSS_SELECTOR, '.Home_FinishButton__1_cWm button.Button_Button__ra12g')