from datetime import time

from selenium.common import ElementClickInterceptedException, TimeoutException
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver: WebDriver, base_url: str):
        self.driver = driver
        self.base_url = base_url.rstrip('/') + '/'


    def open_page(self):
        self.driver.get(f"{self.base_url}")
        return self

    def find(self, by: By, locator: str):
        return self.driver.find_element(by, locator)

    def finds(self, by: By, locator: str):
        return self.driver.find_elements(by, locator)

    def type(self, by: By, locator: str, text: str, clear: bool = True):
        element = self.find(by, locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def push_enter(self, by: By, locator: str):
        element = self.find(by, locator)
        element.send_keys(Keys.ENTER)

    def click(self, by: By, locator: str):
        element = self.find(by, locator)
        element.click()

    def wait_clickable(self, locator, timeout):
        while True:
            try:
                # Wait 1 second to see if element is visible + enabled
                element = WebDriverWait(self.driver, 1).until(
                    EC.element_to_be_clickable(locator)
                )
                return element  # Return element to click
            except ElementClickInterceptedException:
                # Scroll into view and retry
                self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                ActionChains(self.driver).move_to_element(element).perform()
            except TimeoutException:
                if time.time() > 10:
                    raise TimeoutException(f"Element not clickable after {timeout}s: {locator}")
            time.sleep(0.5)  # Small wait before retrying


    def mowe_mouse_to_top(self):
        ActionChains(self.driver).move_by_offset(150,150).perform()