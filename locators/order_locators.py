from selenium.webdriver.common.by import By
from helper import OrderDataGenerator


class OrderLocators:
    
    # Функция для поиска элемента с нужной станцией метро
    @staticmethod
    def STATION_METRO(metro_station):
        return (By.XPATH, f"//div[@class='Order_Text__2broi' and text()='{metro_station}']")
 
    NAME = (By.XPATH, "//input[@type='text' and @placeholder='* Имя']")  #поле имя в форме заказа 
    SURNAME = (By.XPATH, "//input[@type='text' and @placeholder='* Фамилия']")  # поле Фамилия  
    ADDRESS = (By.XPATH, "//input[@type='text' and @placeholder='* Адрес: куда привезти заказ']")  # поле адрес  
    METRO = (By.XPATH, "//input[@tabindex='0' and @placeholder='* Станция метро']") # поле Станция метро
    
    #METRO_LUBYANKA = (By.XPATH, "//div[@class='Order_Text__2broi' and text()='Лубянка']") #станция Лубянка
    #METRO_MITINO = (By.XPATH, "//div[@class='Order_Text__2broi' and text()='Митино']") #станция Митино
    PHONE = (By.XPATH, "//input[@type='text' and @placeholder='* Телефон: на него позвонит курьер']") # поле Телефон
    NEXT_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Далее']") #кнопка далее
    
    #поле когда привезти самокат
    DATE = (By.XPATH, "//input[@class='Input_Input__1iN_Z Input_Responsible__1jDKN react-datepicker-ignore-onclickoutside' and @placeholder='* Когда привезти самокат']") 
    #поле срок аренды
    RENTAL_PERIOD = (By.XPATH, "//div[@class='Dropdown-root']//div[@class='Dropdown-control' and .//div[@class='Dropdown-placeholder' and text()='* Срок аренды']]") 
    CHOICE_RENTAL_PERIOD_ONE_DAY = (By.XPATH, "//div[@class='Dropdown-option' and text()='сутки']") #выбор срока аренды 1 сутки (из выпадающего списка)
    CHOICE_RENTAL_PERIOD_FIVE_DAY = (By.XPATH, "//div[@class='Dropdown-option' and text()='пятеро суток']") #выбор срока аренды 5 суток (из выпадающего списка)

    
    SCOOTER_COLOR_BLACK = (By.XPATH, "//label[text()='чёрный жемчуг']/input") # чёрный жемчуг
    SCOOTER_COLOR_GREY = (By.XPATH, "//label[text()='серая безысходность']/input") # серая безысходность

    COMMENT_FOR_THE_COURIER = (By.XPATH, "//input[@type='text' and @placeholder='Комментарий для курьера']") #комментарий для курьера
    ORDER_BUTTON = (By.XPATH, "//div[@class='Order_Buttons__1xGrp']//button[text()='Заказать']") #кнопка заказать в форме заказа/аренды

    ORDER_WINDOW = (By.CSS_SELECTOR, "div.Order_Modal__YZ-d3") #окно Хотите оформить заказ?
    NO_BUTTON = (By.CSS_SELECTOR, "button.Button_Button__ra12g.Button_Middle__1CSJM.Button_Inverted__3IF-i") # кнопка "Нет" в окне Хотите оформить заказ?
    YES_BUTTON = (By.CSS_SELECTOR, "button.Button_Button__ra12g.Button_Middle__1CSJM") # кнопка "Да" в окне Хотите оформить заказ?


