import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestOrder:

    @allure.title(
        "Позитивный сценарий заказа самоката, кнопка «Заказать»: {entry_point}"
    )
    @pytest.mark.parametrize(
        "entry_point, name, surname, address, metro, phone, date, period, color, comment",
        [
            (
                "top",
                "Иван",
                "Петров",
                "Москва, ул. Ленина, 1",
                "Черкизовская",
                "+79991234567",
                "10.12.2026",
                "сутки",
                "black",
                "Позвоните за час",
            ),
            (
                "bottom",
                "Анна",
                "Смирнова",
                "Москва, пр. Мира, 15",
                "Сокольники",
                "89161234567",
                "15.12.2026",
                "семеро суток",
                "grey",
                "Домофон не работает",
            ),
        ],
    )
    def test_order_scooter_success(
        self,
        driver,
        entry_point,
        name,
        surname,
        address,
        metro,
        phone,
        date,
        period,
        color,
        comment,
    ):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_order_button(entry_point)

        order_page = OrderPage(driver)
        order_page.fill_customer_form(name, surname, address, metro, phone)
        order_page.fill_rent_form(date, period, color, comment)
        order_page.confirm_order()

        assert order_page.is_success_modal_displayed()
