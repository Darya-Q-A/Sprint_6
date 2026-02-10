from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGO_SCOOTER_LOCATOR = (By.CLASS_NAME, 'Header_LogoScooter__3lsAR') #логотип самоката
    LOGO_YANDEX_LOCATOR = (By.CLASS_NAME, 'Header_LogoYandex__3TSOI') #логотип яндекса

    #верхняя кнопка заказать
    TOP_BUTTON_ORDER_LOCATOR = (By.XPATH, "//div[@class='Header_Nav__AGCXC']//button[@class='Button_Button__ra12g' and text()='Заказать']")
    #нижняя кнопка заказать
    BOTTOM_BUTTON_ORDER_LOCATOR = (By.XPATH, "//div[@class='Home_FinishButton__1_cWm']//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    