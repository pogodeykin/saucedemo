import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Открыть страницу: {url}")
    def open(self, url):
        self.driver.get(url)
        return self

    @allure.step("Нажать на элемент: {locator}")
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        return self

    @allure.step("Ввести значение в поле: {locator}")
    def type(self, locator, value):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(value)
        return self

    @allure.step("Получить текст элемента: {locator}")
    def text(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    @allure.step("Найти элементы: {locator}")
    def elements(self, locator):
        return self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )