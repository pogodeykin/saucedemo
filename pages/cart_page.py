from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.checkout_page import CheckoutInfoPage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".cart_item")
    CHECKOUT = (By.ID, "checkout")

    def item_names(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))

        return [
            item.find_element(
                By.CSS_SELECTOR, ".inventory_item_name"
            ).text
            for item in self.driver.find_elements(*self.ITEMS)
        ]

    def remove_item(self, item_name):
        row_locator = (
            By.XPATH,
            "//div[contains(@class, 'cart_item')]"
            f"[.//*[contains(@class, 'inventory_item_name') "
            f"and normalize-space()='{item_name}']]",
        )

        row = self.wait.until(
            EC.visibility_of_element_located(row_locator)
        )
        row.find_element(By.CSS_SELECTOR, "button").click()

        self.wait.until(
            EC.invisibility_of_element_located(row_locator)
        )
        return self

    def checkout(self) -> CheckoutInfoPage:
        self.click(self.CHECKOUT)
        return CheckoutInfoPage(self.driver)