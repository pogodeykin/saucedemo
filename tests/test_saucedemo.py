import allure
import pytest

from models.data import (
    INVALID_CUSTOMERS,
    VALID_CUSTOMER,
    VALID_USER,
)
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutInfoPage, CheckoutOverviewPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@allure.title("Успешная авторизация")
@allure.description(
    "Вход с корректными данными открывает каталог товаров."
)
def test_successful_login(driver):
    LoginPage(driver).login(
        VALID_USER.username,
        VALID_USER.password,
    )

    assert InventoryPage(driver).title() == "Products"


@pytest.mark.parametrize(
    ("username", "password", "expected_error"),
    [
        ("standard_user", "", "Epic sadface: Password is required"),
        ("", "secret_sauce", "Epic sadface: Username is required"),
    ],
)
@allure.title("Авторизация с незаполненным полем")
@allure.description(
    "Проверяется сообщение об ошибке, если введён только логин "
    "или только пароль."
)
def test_login_with_one_empty_field(
    driver, username, password, expected_error
):
    page = LoginPage(driver).login(username, password)

    assert page.error_text() == expected_error


@pytest.mark.parametrize(
    ("username", "password"),
    [
        ("wrong_user", "wrong_password"),
        ("standard_user", "wrong_password"),
    ],
)
@allure.title("Авторизация с некорректными данными")
@allure.description(
    "Проверяется сообщение об ошибке при вводе неверного логина и/или пароля."
)
def test_login_with_invalid_credentials(driver, username, password):
    page = LoginPage(driver).login(username, password)

    assert page.error_text() == (
        "Epic sadface: Username and password do not match any user in this service"
    )


@allure.title("Сортировка товаров по возрастанию цены")
@allure.description(
    "После выбора сортировки цены товаров идут от меньшей к большей."
)
def test_sort_products_by_price_ascending(driver):
    LoginPage(driver).login(
        VALID_USER.username,
        VALID_USER.password,
    )

    prices = InventoryPage(driver).sort_price_low_to_high().prices()

    assert prices == sorted(prices)


@allure.title("Удаление товара из корзины")
@allure.description(
    "Добавленный товар удаляется из корзины и отсутствует в её списке."
)
def test_remove_product_from_cart(driver):
    LoginPage(driver).login(
        VALID_USER.username,
        VALID_USER.password,
    )

    cart = (
        InventoryPage(driver)
        .add_item("Sauce Labs Backpack")
        .open_cart()
    )

    assert "Sauce Labs Backpack" in cart.item_names()

    cart.remove_item("Sauce Labs Backpack")

    assert "Sauce Labs Backpack" not in cart.item_names()


@allure.title("Позитивное оформление заказа")
@allure.description(
    "Заказ с корректно заполненными данными оформляется успешно."
)
def test_successful_checkout(driver):
    LoginPage(driver).login(
        VALID_USER.username,
        VALID_USER.password,
    )

    info = (
        InventoryPage(driver)
        .add_item("Sauce Labs Backpack")
        .open_cart()
        .checkout()
    )

    info.fill_first_name(VALID_CUSTOMER.first_name)
    info.fill_last_name(VALID_CUSTOMER.last_name)
    info.fill_postal_code(VALID_CUSTOMER.postal_code)
    info.continue_checkout()

    overview = CheckoutOverviewPage(driver)


    overview.finish()

    assert overview.confirmation_text() == "Thank you for your order!"


@allure.title("Итоговая сумма пустого заказа")
@allure.description(
    "Проверяется отсутствие товаров и пустое значение итоговой суммы."
)
def test_empty_cart_checkout_total(driver):
    LoginPage(driver).login(
        VALID_USER.username,
        VALID_USER.password,
    )

    info = (
        InventoryPage(driver)
        .open_cart()
        .checkout()
    )

    info.fill_first_name(VALID_CUSTOMER.first_name)
    info.fill_last_name(VALID_CUSTOMER.last_name)
    info.fill_postal_code(VALID_CUSTOMER.postal_code)
    info.continue_checkout()

    overview = CheckoutOverviewPage(driver)

    assert overview.item_count() == 0
    assert overview.total_text().strip() == "Total: $0.00"


@pytest.mark.parametrize(
    "customer",
    INVALID_CUSTOMERS,
    ids=("missing-first-name", "missing-last-name", "missing-postal-code"),
)
@allure.title("Проверка обязательных полей оформления")
@allure.description(
    "При пропуске обязательного поля отображается соответствующее сообщение."
)
def test_checkout_required_field_validation(driver, customer):
    LoginPage(driver).login(
        VALID_USER.username,
        VALID_USER.password,
    )

    info = (
        InventoryPage(driver)
        .add_item("Sauce Labs Backpack")
        .open_cart()
        .checkout()
    )

    info.fill_first_name(customer.first_name)
    info.fill_last_name(customer.last_name)
    info.fill_postal_code(customer.postal_code)
    info.continue_checkout()

    assert info.error_text() == customer.expected_error


@allure.title("Сохранение корзины после повторного входа")
@allure.description(
    "Проверяется сохранение добавленного товара после logout и повторной авторизации."
)
def test_cart_persists_after_logout_and_login(driver):
    LoginPage(driver).login(
        VALID_USER.username,
        VALID_USER.password,
    )

    login_page = (
        InventoryPage(driver)
        .add_item("Sauce Labs Backpack")
        .logout()
    )

    login_page.login(
        VALID_USER.username,
        VALID_USER.password,
    )

    cart = InventoryPage(driver).open_cart()

    assert "Sauce Labs Backpack" in cart.item_names()