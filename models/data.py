from dataclasses import dataclass


@dataclass(frozen=True)
class Credentials:
    username: str
    password: str


@dataclass(frozen=True)
class Customer:
    first_name: str
    last_name: str
    postal_code: str
    expected_error: str | None = None


VALID_USER = Credentials(
    username="standard_user",
    password="secret_sauce",
)

VALID_CUSTOMER = Customer(
    first_name="Ivan",
    last_name="Ivanov",
    postal_code="12345",
)

INVALID_CUSTOMERS = (
    Customer(
        first_name="",
        last_name="Ivanov",
        postal_code="12345",
        expected_error="Error: First Name is required",
    ),
    Customer(
        first_name="Ivan",
        last_name="",
        postal_code="12345",
        expected_error="Error: Last Name is required",
    ),
    Customer(
        first_name="Ivan",
        last_name="Ivanov",
        postal_code="",
        expected_error="Error: Postal Code is required",
    ),
)