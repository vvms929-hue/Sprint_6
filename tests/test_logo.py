import allure

from pages.order_page import OrderPage
from urls import MAIN_URL, ORDER_URL


class TestLogo:

    @allure.title("Клик по логотипу «Самоката» ведёт на главную страницу")
    def test_scooter_logo_opens_main_page(self, driver):
        order_page = OrderPage(driver)
        order_page.open(ORDER_URL)
        order_page.click_scooter_logo()

        assert order_page.get_current_url() == MAIN_URL

    @allure.title("Клик по логотипу Яндекса открывает Дзен в новой вкладке")
    def test_yandex_logo_opens_dzen(self, driver):
        order_page = OrderPage(driver)
        order_page.click_yandex_logo()
        order_page.switch_to_new_tab()

        assert "dzen.ru" in order_page.wait_url_contains("dzen.ru")
