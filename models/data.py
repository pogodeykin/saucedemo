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


VALID_USER = Credentials("standard_user", "secret_sauce")
VALID_CUSTOMER = Customer("Pogodeykin", "Anatoliy", "12345")
