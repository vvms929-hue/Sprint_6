import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


# Главная страница
class MainPage(BasePage):

    @allure.step("Нажимаем кнопку «Заказать» вверху страницы")
    def click_top_order_button(self):
        self.click(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step("Нажимаем кнопку «Заказать» внизу страницы")
    def click_bottom_order_button(self):
        self.scroll_to(MainPageLocators.BOTTOM_ORDER_BUTTON)
        self.click(MainPageLocators.BOTTOM_ORDER_BUTTON)

    # точка входа в заказ: 'top' или 'bottom'
    @allure.step("Нажимаем кнопку «Заказать»: {position}")
    def click_order_button(self, position):
        if position == "top":
            self.click_top_order_button()
        else:
            self.click_bottom_order_button()

    @allure.step("Раскрываем вопрос №{index} и получаем текст ответа")
    def get_answer_text(self, index):
        question = self.format_locator(MainPageLocators.FAQ_QUESTION, index)
        answer = self.format_locator(MainPageLocators.FAQ_ANSWER, index)
        self.scroll_to(question)
        self.click(question)
        return self.get_text(answer)
