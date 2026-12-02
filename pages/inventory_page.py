from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.login_page import LoginPage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    SORT = (By.CSS_SELECTOR, ".product_sort_container")
    ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def title(self):
        return self.text(self.TITLE)

    def sort_price_low_to_high(self):
        select_element = self.wait.until(
            EC.presence_of_element_located(self.SORT)
        )
        Select(select_element).select_by_value("lohi")
        return self

    def prices(self):
        return [
            float(element.text.replace("$", ""))
            for element in self.elements(self.PRICES)
        ]

    def add_item(self, item_name):
        card_locator = (
            By.XPATH,
            "//div[contains(concat(' ', normalize-space(@class), ' '), "
            "' inventory_item ')]"
            f"[.//*[contains(@class, 'inventory_item_name') "
            f"and normalize-space()='{item_name}']]",
        )

        card = self.wait.until(
            EC.presence_of_element_located(card_locator)
        )
        card.find_element(By.CSS_SELECTOR, "button").click()

        remove_button_locator = (
            By.XPATH,
            f"{card_locator[1]}//button[normalize-space()='Remove']",
        )
        self.wait.until(
            EC.presence_of_element_located(remove_button_locator)
        )
        return self

    def open_cart(self) -> CartPage:
        self.click(self.CART_LINK)
        self.wait.until(EC.url_contains("cart.html"))
        return CartPage(self.driver)

    def logout(self) -> LoginPage:
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
        self.wait.until(
            EC.visibility_of_element_located(LoginPage.USERNAME)
        )
        return LoginPage(self.driver)