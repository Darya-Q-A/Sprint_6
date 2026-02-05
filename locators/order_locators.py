from selenium.webdriver.common.by import By


class OrderLocators:
    NAME = (By.XPATH, "//div[contains(@class, 'Input_InputContainer__3NykH')]//input[@placeholder='* Имя']")  #поле имя в форме заказа 
    SURNAME = (By.XPATH, "//div[contains(@class, 'Input_InputContainer__3NykH')]//input[@placeholder='* Фамилия']")  # поле Фамилия  
    ADDRESS = (By.XPATH, "//div[contains(@class, 'Input_InputContainer__3NykH')]//input[@placeholder='* Адрес: куда привезти заказ']")  # поле адрес  
    METRO = (By.XPATH, "//div[contains(@class, 'select-search__value')]//input[@placeholder='* Станция метро']") # поле Станция метро
    
    PHONE = (By.XPATH, "//div[contains(@class, 'Input_InputContainer__3NykH')]//input[@placeholder='* Телефон: на него позвонит курьер']") # поле Телефон
    NEXT_BUTTON = (By.XPATH, "//button[contains(text(), 'Далее')]") #кнопка далее
    
    DATE = (By.CSS_SELECTOR, "div.react-datepicker__input-container > input") #поле когда привезти самокат
    CALENDAR = (By.XPATH, "//div[contains(@class, 'react-datepicker')]") #выпадающий календарь
    #попробовать рандом на дату
    
    RENTAL_PERIOD = (By.CSS_SELECTOR, "div.Dropdown-root div.Dropdown-control") #поле срок аренды
    CHOICE_RENTAL_PERIOD = (By.CSS_SELECTOR, ".Dropdown-menu div.Dropdown-option") #выбор срока аренды (из выпадающего списка)
    
    SCOOTER_COLOR_BLACK = (By.ID, 'black') # чёрный жемчуг
    SCOOTER_COLOR_GREY = (By.ID, 'grey') # серая безысходность

    COMMENT_FOR_THE_COURIER = (By.XPATH, "//input[@placeholder='Комментарий для курьера']") #комментарий для курьера
    ORDER_BUTTON = (By.CSS_SELECTOR, "button.Button_Button__ra12g.Button_Middle__1CSJM") #кнопка заказать в форме заказа/аренды
