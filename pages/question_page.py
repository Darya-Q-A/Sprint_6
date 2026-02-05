#import allure
from pages.base_page import BasePage
from locators.questions_locators import ImportantQuestionLocators

class QuestionsPage(BasePage):
    #@allure.step("Скролл до раздела с вопросами")  
    def scroll_to_questions(self):
        self.scroll_to_element(ImportantQuestionLocators.SECTION_QUESTION)

    #@allure.step("Кликнуть по вопросу")
    def click_question(self, locator):
        self.click_on_element(locator)

    #@allure.step("Получить текст ответа")
    def get_answer_text(self,locator):
        self.wait_for_element(locator) 
        return self.get_text_from_p_element(locator)
   
        
        
