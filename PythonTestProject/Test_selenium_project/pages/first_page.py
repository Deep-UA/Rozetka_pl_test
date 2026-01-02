from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from .base_page import BasePage

class FirstPage(BasePage):

    search_loc = (By.CSS_SELECTOR, 'input[name=search]')

    trust_all_btn_loc = (By.CSS_SELECTOR, 'div#onetrust-button-group  #onetrust-accept-btn-handler')

    close_newsletter = (By.CSS_SELECTOR, 'div.exponea-wrap > span')

    items_with_mac = (By.XPATH, "//a[contains(@title, 'MacBook')]")

    first_laptop_loc = (By.CSS_SELECTOR, 'img[src*="content"][title*="Laptop"]')

    basket_loc = [By.CSS_SELECTOR, "use[href*='#icon-header-basket']"]

    item_name_loc = [By.CSS_SELECTOR, "h1.title__font"]

    first_buy_button = [By.CSS_SELECTOR, "button.buy-button.button"]

    rz_top_baner_loc = [By.CSS_SELECTOR, "rz-top-page-banner"]

    item_inbasket_name_loc = [By.CSS_SELECTOR, "div.cart-product__main"]

    ellipsis_in_cart_loc = [By.CSS_SELECTOR, "#cartProductActions0"]

    delete_in_cart_loc = [By.CSS_SELECTOR, "rz-trash-icon > button"]

    empty_cart_loc = [By.CSS_SELECTOR, "div.cart-dummy"]


    def trust_all(self):
        self.find(*self.trust_all_btn_loc).click()

    def refuse_newsletter(self):
        self.find(*self.close_newsletter).click()

    def search_product(self, product:str):
        self.type(*self.search_loc, text=product)
        self.push_enter(*self.search_loc)
