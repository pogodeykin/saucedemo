from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def fill_first_name(self, value):
        return self.type(self.FIRST_NAME, value)

    def fill_last_name(self, value):
        return self.type(self.LAST_NAME, value)

    def fill_postal_code(self, value):
        return self.type(self.POSTAL_CODE, value)

    def continue_checkout(self):
        return self.click(self.CONTINUE)

    def error_text(self):
        return self.text(self.ERROR)


class CheckoutOverviewPage(BasePage):
    ITEMS = (By.CSS_SELECTOR, ".cart_item")
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
    FINISH = (By.ID, "finish")
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def total_text(self):
        return self.text(self.TOTAL)

    def finish(self):
        return self.click(self.FINISH)

    def confirmation_text(self):
        return self.text(self.COMPLETE_HEADER)
