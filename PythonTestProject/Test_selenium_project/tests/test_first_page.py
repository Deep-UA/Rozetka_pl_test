
import time

from selenium.common import NoSuchElementException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from pages.checkout_page import CheckOutPage
from pages.first_page import FirstPage

class TestFirstPage:

    def test_find_macbooks(self, driver, base_url):
        page = FirstPage(driver, base_url).open_page()
        try:
            page.trust_all()
        except NoSuchElementException as e:
            print(f"Element not found: {e}")
        try:
            page.refuse_newsletter()
        except NoSuchElementException as e:
            print(f"Element not found: {e}")
        page.search_product("macbook")
        items = page.finds(*page.items_with_mac)
        assert len(items) > 10, "number of items should be more then ten"




    def test_add_to_cart_first_mac(self, driver, base_url):
        page = FirstPage(driver, base_url).open_page()
        page.trust_all()
        page.refuse_newsletter()
        page.search_product("macbook")
        elements = page.finds(*page.first_laptop_loc)
        if elements:
            elements[0].click()  # Click the first matching element
        else:
            print("No elements found")
        item_name_text = page.find(*page.item_name_loc).text
        page.mowe_mouse_to_top()
        buy_button = page.wait_clickable(page.first_buy_button, 10)
        buy_button.click()
        item_name_inbasket = page.find(*page.item_inbasket_name_loc).text
        assert item_name_text == item_name_inbasket, "Item name in basket is different"

    def test_delete_from_card(self, driver, base_url):
        page = FirstPage(driver, base_url).open_page()
        page.trust_all()
        page.refuse_newsletter()
        page.search_product("macbook")
        elements = page.finds(*page.first_laptop_loc)
        if elements:
            elements[0].click()  # Click the first matching element
        else:
            print("No elements found")
        page.mowe_mouse_to_top()
        buy_button = page.wait_clickable(page.first_buy_button, 10)
        buy_button.click()
        page.click(*page.ellipsis_in_cart_loc)
        page.click(*page.delete_in_cart_loc)
        assert page.find(*page.empty_cart_loc).is_displayed(), "epmpty cart image wasn't displeyed"
