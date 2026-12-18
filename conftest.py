import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver

load_dotenv()


@pytest.fixture
def driver():
    if os.getenv("BROWSER_TYPE") == "edge":
        driver = webdriver.Edge()
    else:
        driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(os.getenv("URL"))
    yield driver
    driver.quit()
