from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from .base_page import BasePage

class CheckOutPage(BasePage):

    basket_loc = [By.CSS_SELECTOR, "use[href*='#icon-header-basket']"]