import os

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utilities.utils import Utils


def login(driver):
    user_id, password = Utils.read_data()
    LoginPage(driver).login(user_id, password)
    home = HomePage(driver)
    # also waits for the home page to load
    assert home.is_displayed(home.manager_link)
    return home


def test_tc1_login_title(driver):
    assert driver.title == os.getenv("LOGIN_TITLE")


def test_tc2_login_elements(driver):
    page = LoginPage(driver)
    assert driver.find_element(*page.user_id).is_displayed()
    assert driver.find_element(*page.password).is_displayed()
    assert driver.find_element(*page.login_button).get_attribute("value") == "LOGIN"
    assert driver.find_element(*page.reset_button).get_attribute("value") == "RESET"


def test_tc3_login(driver):
    login(driver)


def test_tc4_home_title(driver):
    login(driver)
    assert driver.title == os.getenv("HOME_TITLE")


def test_tc5_home_elements(driver):
    home = login(driver)
    assert home.is_displayed(home.new_customer_link)
