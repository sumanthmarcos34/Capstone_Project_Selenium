from selenium.webdriver.common.by import By


class HomePage:
    manager_link = (By.LINK_TEXT, "Manager")
    new_customer_link = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver):
        self.driver = driver

    def is_displayed(self, locator):
        return self.driver.find_element(*locator).is_displayed()
