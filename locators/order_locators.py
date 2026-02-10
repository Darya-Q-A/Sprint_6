from selenium.webdriver.common.by import By


class OrderLocators:

    # Функция для поиска элемента с нужной станцией метро
    @staticmethod
    def STATION_METRO(metro_station):
        return (By.XPATH, f"//div[@class='Order_Text__2broi' and text()='{metro_station}']")
    
    Window_COOKIE = (By.ID, "rcc-confirm-button") # кнопка "да,все привыкли" в окне про печеньки
       
    NAME = (By.XPATH, "//input[@type='text' and @placeholder='* Имя']")  #поле имя в форме заказа 
    SURNAME = (By.XPATH, "//input[@type='text' and @placeholder='* Фамилия']")  # поле Фамилия  
    ADDRESS = (By.XPATH, "//input[@type='text' and @placeholder='* Адрес: куда привезти заказ']")  # поле адрес  
    METRO = (By.XPATH, "//input[@tabindex='0' and @placeholder='* Станция метро']") # поле Станция метро
    
    PHONE = (By.XPATH, "//input[@type='text' and @placeholder='* Телефон: на него позвонит курьер']") # поле Телефон
    NEXT_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Далее']") #кнопка далее
    
    #поле когда привезти самокат
    DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']") #поле срок аренды
    CALENDAR_CLOSE = (By.XPATH, "//div[contains(@class, 'Order_Form')]") #для закрытия календаря (клик мимо календаря)
    RENTAL_PERIOD = (By.CLASS_NAME, "Dropdown-control") 
    CHOICE_RENTAL_PERIOD_ONE_DAY = (By.XPATH, "//div[@class='Dropdown-option' and text()='сутки']") #выбор срока аренды 1 сутки (из выпадающего списка)
    CHOICE_RENTAL_PERIOD_FIVE_DAY = (By.XPATH, "//div[@class='Dropdown-option' and text()='пятеро суток']") #выбор срока аренды 5 суток (из выпадающего списка)

    
    SCOOTER_COLOR_BLACK = (By.XPATH, "//label[text()='чёрный жемчуг']/input") # чёрный жемчуг
    SCOOTER_COLOR_GREY = (By.XPATH, "//label[text()='серая безысходность']/input") # серая безысходность

    COMMENT_FOR_THE_COURIER = (By.XPATH, "//input[@type='text' and @placeholder='Комментарий для курьера']") #комментарий для курьера
    ORDER_BUTTON = (By.XPATH, "//div[@class='Order_Buttons__1xGrp']//button[text()='Заказать']") #кнопка заказать в форме заказа/аренды

    ORDER_WINDOW = (By.CSS_SELECTOR, "div.Order_Modal__YZ-d3") # окно Хотите оформить заказ?
    YES_BUTTON = (By.XPATH, "//button[text()='Да']") # кнопка "Да" в окне Хотите оформить заказ?
    SUCCESSFUL_ORDER = (By.CSS_SELECTOR, "div.Order_ModalHeader__3FDaJ") # кнопка посмотреть заказ в окне Заказ оформлен
    
    Window_COOKIE = (By.ID, "rcc-confirm-button") # кнопка "да,все привыкли" в окне про печеньки
   



