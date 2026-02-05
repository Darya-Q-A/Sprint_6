from selenium.webdriver.common.by import By


class ImportantQuestionLocators:
    SECTION_QUESTION = (By.CLASS_NAME, 'Home_FourPart__1uthg')

    HOW_MUCH_LOCATOR = (By.ID, 'accordion__heading-0') #Сколько это стоит? И как оплатить?
    ANSWER_HOW_MUCH_LOCATOR = (By.ID, 'accordion__panel-0') # ответ на - Сколько это стоит? И как оплатить?
 
    SEVERAL_SCOOTERS_LOCATOR = (By.ID, 'accordion__heading-1') #Хочу сразу несколько самокатов! Так можно?
    ANSWER_SEVERAL_SCOOTERS_LOCATOR = (By.ID, 'accordion__panel-1') # ответ на - Хочу сразу несколько самокатов! Так можно?
        
    RENTAL_TIME_LOCATOR = (By.ID, 'accordion__heading-2') #Как рассчитывается время аренды?
    ANSWER_RENTAL_TIME_LOCATOR = (By.ID, 'accordion__panel-2') # ответ на - Как рассчитывается время аренды?
   
    ORDER_TODAY_LOCATOR = (By.ID, 'accordion__heading-3') #Можно ли заказать самокат прямо на сегодня?
    ANSWER_ORDER_TODAY_LOCATOR = (By.ID, 'accordion__panel-3') # ответ на - Можно ли заказать самокат прямо на сегодня?
    
    EXTEND_ORDER_LOCATOR = (By.ID, 'accordion__heading-4') #Можно ли продлить заказ или вернуть самокат раньше?
    ANSWER_EXTEND_ORDER_LOCATOR = (By.ID, 'accordion__panel-4') # ответ на - Можно ли продлить заказ или вернуть самокат раньше?
    
    BRING_CHARGERS_LOCATOR = (By.ID, 'accordion__heading-5') #Вы привозите зарядку вместе с самокатом?
    ANSWER_BRING_CHARGERS_LOCATOR = (By.ID, 'accordion__panel-5') # ответ на - Вы привозите зарядку вместе с самокатом?
    
    CANCEL_ORDER_LOCATOR = (By.ID, 'accordion__heading-6') #Можно ли отменить заказ?
    ANSWER_CANCEL_ORDER_LOCATOR = (By.ID, 'accordion__panel-6') # ответ на - Можно ли отменить заказ?
    
    OUTSIDE_MKAD_LOCATOR = (By.ID, 'accordion__heading-7') #Я живу за МКАДом, привезёте? (тест упадет?)
    ANSWER_OUTSIDE_MKAD_LOCATOR = (By.ID, 'accordion__panel-7') # ответ на - Я живу за МКАДом, привезёте?