import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.base_page_locators import BasePageLocators


# Базовая страница
class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открываем страницу {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Ждём появления элемента {locator}")
    def find_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    @allure.step("Кликаем по элементу {locator}")
    def click(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        ).click()

    @allure.step("Вводим {text} в поле {locator}")
    def send_keys(self, locator, text):
        self.find_visible(locator).send_keys(text)

    @allure.step("Получаем текст элемента {locator}")
    def get_text(self, locator):
        return self.find_visible(locator).text

    @allure.step("Прокручиваем страницу до элемента {locator}")
    def scroll_to(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Проверяем, что элемент {locator} отображается")
    def is_displayed(self, locator):
        return self.find_visible(locator).is_displayed()

    @allure.step("Получаем адрес текущей страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Подставляем {value} в локатор {locator}")
    def format_locator(self, locator, value):
        method, template = locator
        return method, template.format(value)

    @allure.step("Принимаем cookies")
    def accept_cookies(self):
        self.click(BasePageLocators.COOKIE_BUTTON)

    @allure.step("Нажимаем на логотип «Самоката»")
    def click_scooter_logo(self):
        self.click(BasePageLocators.SCOOTER_LOGO)

    @allure.step("Нажимаем на логотип Яндекса")
    def click_yandex_logo(self):
        self.click(BasePageLocators.YANDEX_LOGO)

    @allure.step("Переключаемся на новую вкладку")
    def switch_to_new_tab(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.number_of_windows_to_be(2)
        )
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Ждём, что адрес страницы содержит «{text}»")
    def wait_url_contains(self, text, timeout=15):
        WebDriverWait(self.driver, timeout).until(
            expected_conditions.url_contains(text)
        )
        return self.driver.current_url
