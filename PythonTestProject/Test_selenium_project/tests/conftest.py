import os
import sys
from webbrowser import Chrome

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

# Ensure project root is importable when running from any CWD (e.g., tests/)
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)


from config import settings

def _create_driver():
    browser = os.getenv("BROWSER", settings.BROWSER).lower()
    headless = os.getenv("HEADLESS", str(settings.HEADLESS)).lower() in ("1", "true", "yes")
    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser}")
    driver.implicitly_wait(settings.IMPLICIT_WAIT)
    driver.set_page_load_timeout(settings.PAGELOAD_TIMEOUT)
    return driver

@pytest.fixture(scope="session")
def base_url():
    return settings.BASE_URL


@pytest.fixture(scope="function")
def driver():
    driver = _create_driver()
    yield driver
    driver.quit()
