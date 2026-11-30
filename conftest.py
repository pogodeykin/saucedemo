import os

import allure
import pytest
from allure_commons.types import AttachmentType
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=os.getenv("BROWSER", "chrome"),
        choices=("chrome", "firefox"),
        help="Браузер для запуска тестов: chrome или firefox",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Запустить браузер без графического окна",
    )


@pytest.fixture
def browser(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()

        if headless:
            options.add_argument("--headless=new")

        options.add_argument("--window-size=1440,1000")
        browser_instance = webdriver.Chrome(options=options)

    else:  # firefox
        options = webdriver.FirefoxOptions()

        if headless:
            options.add_argument("-headless")

        browser_instance = webdriver.Firefox(options=options)
        browser_instance.set_window_size(1440, 1000)

    browser_instance.implicitly_wait(0)

    yield browser_instance

    browser_instance.quit()


@pytest.fixture
def driver(browser):
    """Алиас для тестов, которые используют аргумент driver."""
    return browser


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser_instance = item.funcargs.get("browser")

        if browser_instance is None:
            browser_instance = item.funcargs.get("driver")

        if browser_instance is not None:
            allure.attach(
                browser_instance.get_screenshot_as_png(),
                name=f"{item.name}-failure",
                attachment_type=AttachmentType.PNG,
            )
