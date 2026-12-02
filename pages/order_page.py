import allure
from selenium.webdriver.common.keys import Keys

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


# Страница оформления заказа
class OrderPage(BasePage):

    @allure.step("Выбираем станцию метро «{station}»")
    def select_metro(self, station):
        self.click(OrderPageLocators.METRO_INPUT)
        self.find_visible(OrderPageLocators.METRO_LIST, timeout=30)
        self.send_keys(OrderPageLocators.METRO_INPUT, station)
        self.click(self.format_locator(OrderPageLocators.METRO_OPTION, station))

    @allure.step("Заполняем форму «Для кого самокат»")
    def fill_customer_form(self, name, surname, address, metro, phone):
        self.send_keys(OrderPageLocators.NAME_INPUT, name)
        self.send_keys(OrderPageLocators.SURNAME_INPUT, surname)
        self.send_keys(OrderPageLocators.ADDRESS_INPUT, address)
        self.select_metro(metro)
        self.send_keys(OrderPageLocators.PHONE_INPUT, phone)
        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Указываем дату доставки {date}")
    def set_date(self, date):
        self.send_keys(OrderPageLocators.DATE_INPUT, date)
        self.send_keys(
            OrderPageLocators.DATE_INPUT, Keys.ENTER
        )  # Enter закрывает календарь

    @allure.step("Выбираем срок аренды «{period}»")
    def select_rental_period(self, period):
        self.click(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        self.click(self.format_locator(OrderPageLocators.RENTAL_PERIOD_OPTION, period))

    @allure.step("Заполняем форму «Про аренду»")
    def fill_rent_form(self, date, period, color, comment):
        self.set_date(date)
        self.select_rental_period(period)
        self.click(self.format_locator(OrderPageLocators.COLOR_CHECKBOX, color))
        self.send_keys(OrderPageLocators.COMMENT_INPUT, comment)
        self.click(OrderPageLocators.ORDER_BUTTON)

    @allure.step("Подтверждаем заказ: нажимаем «Да»")
    def confirm_order(self):
        self.click(OrderPageLocators.CONFIRM_YES_BUTTON)

    @allure.step("Проверяем, что появилось окно «Заказ оформлен»")
    def is_success_modal_displayed(self):
        return self.is_displayed(OrderPageLocators.SUCCESS_MODAL_HEADER)
