from selenium.webdriver.common.by import By


class BasePageLocators:
    SCOOTER_LOGO = (
        By.XPATH,
        "//a[contains(@class, 'Header_LogoScooter')]",
    )  # логотип «Самоката»
    YANDEX_LOGO = (
        By.XPATH,
        "//a[contains(@class, 'Header_LogoYandex')]",
    )  # логотип Яндекса
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")  # кнопка «да все привыкли»
