from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    SORT = (By.CSS_SELECTOR, ".product_sort_container")
    ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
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
        slug = item_name.lower().replace(" ", "-")
        add_button = (
            By.CSS_SELECTOR,
            f"[data-test='add-to-cart-{slug}']",
        )

        badges = self.driver.find_elements(*self.CART_BADGE)
        previous_count = int(badges[0].text) if badges else 0

        self.click(add_button)

        def cart_count_increased(driver):
            badges = driver.find_elements(*self.CART_BADGE)
            current_count = int(badges[0].text) if badges else 0
            return current_count == previous_count + 1

        self.wait.until(cart_count_increased)
        return self

    def open_cart(self):
        self.click(self.CART_LINK)
        self.wait.until(EC.url_contains("cart.html"))
        return self

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
        return self
