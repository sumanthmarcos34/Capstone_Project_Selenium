from selenium.webdriver.common.by import By


class LoginPage:
    user_id = (By.NAME, "uid")
    password = (By.NAME, "password")
    login_button = (By.NAME, "btnLogin")
    reset_button = (By.NAME, "btnReset")

    def __init__(self, driver):
        self.driver = driver

    def login(self, user_id, password):
        self.driver.find_element(*self.user_id).send_keys(user_id)
        assert self.driver.find_element(*self.user_id).get_attribute("value") == user_id
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.login_button).click()
