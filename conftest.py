import pytest
from selenium import webdriver

from urls import MAIN_URL


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.get(MAIN_URL)
    yield driver
    driver.quit()
