from selenium.webdriver.common.by import By

from config.settings import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def open_login(self):
        return self.open(BASE_URL)

    def enter_username(self, username):
        return self.type(self.USERNAME, username)

    def enter_password(self, password):
        return self.type(self.PASSWORD, password)

    def submit(self):
        return self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        return (
            self.open_login()
            .enter_username(username)
            .enter_password(password)
            .submit()
        )

    def error_text(self):
        return self.text(self.ERROR)
