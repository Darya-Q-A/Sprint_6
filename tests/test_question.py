import allure
import pytest
from selenium.webdriver.firefox.webdriver import WebDriver
from pages.question_page import QuestionsPage
from locators.questions_locators import ImportantQuestionLocators

class TestAnswerOnQuestion:

    @allure.title("Тест ожидаемых ответов на важные вопросы")
    @allure.description("Скроллит до раздела с важными вопросами, кликает по каждому вопросы и сравнивает текст ответа с правильным")
    @pytest.mark.parametrize("question_locator, answer_locator, expected_answer", [
        (ImportantQuestionLocators.HOW_MUCH_LOCATOR, ImportantQuestionLocators.ANSWER_HOW_MUCH_LOCATOR, "Сутки — 400 рублей. Оплата курьеру — наличными или картой."),
        (ImportantQuestionLocators.SEVERAL_SCOOTERS_LOCATOR, ImportantQuestionLocators.ANSWER_SEVERAL_SCOOTERS_LOCATOR, "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."),
        (ImportantQuestionLocators.RENTAL_TIME_LOCATOR, ImportantQuestionLocators.ANSWER_RENTAL_TIME_LOCATOR, "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."),
        (ImportantQuestionLocators.ORDER_TODAY_LOCATOR, ImportantQuestionLocators.ANSWER_ORDER_TODAY_LOCATOR, "Только начиная с завтрашнего дня. Но скоро станем расторопнее."),
        (ImportantQuestionLocators.EXTEND_ORDER_LOCATOR, ImportantQuestionLocators.ANSWER_EXTEND_ORDER_LOCATOR, "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."),
        (ImportantQuestionLocators.BRING_CHARGERS_LOCATOR, ImportantQuestionLocators.ANSWER_BRING_CHARGERS_LOCATOR, "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."),
        (ImportantQuestionLocators.CANCEL_ORDER_LOCATOR, ImportantQuestionLocators.ANSWER_CANCEL_ORDER_LOCATOR, "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."),
        (ImportantQuestionLocators.OUTSIDE_MKAD_LOCATOR, ImportantQuestionLocators.ANSWER_OUTSIDE_MKAD_LOCATOR, "Да, обязательно. Всем самокатов! И Москве, и Московской области."),
    ])

    def test_answer_on_question(self, driver, question_locator, answer_locator, expected_answer):
        questions_page = QuestionsPage(driver)
        questions_page.scroll_to_questions() 
        questions_page.click_question(question_locator) 
        answer_text = questions_page.get_answer_text(answer_locator)

        assert answer_text == expected_answer, f'Ответ для вопроса {question_locator} не совпадает. Ожидалось: {expected_answer}, но было: {answer_text}'