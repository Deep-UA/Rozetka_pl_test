from selenium.webdriver import ActionChains as AC
from selenium.webdriver.common.by import By

from tests.conftest import driver
from .base_page import BasePage


class InputsPage(BasePage):
    PATH = "inputs"

    input_loc = (By.CSS_SELECTOR, 'input[type="number"]')

