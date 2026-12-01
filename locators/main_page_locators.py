from selenium.webdriver.common.by import By


# Локаторы главной страницы
class MainPageLocators:
    TOP_ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']",
    )  # «Заказать» вверху
    BOTTOM_ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']",
    )  # «Заказать» внизу

    FAQ_QUESTION = (By.ID, "accordion__heading-{}")  # вопрос (стрелочка)
    FAQ_ANSWER = (By.ID, "accordion__panel-{}")  # текст ответа
