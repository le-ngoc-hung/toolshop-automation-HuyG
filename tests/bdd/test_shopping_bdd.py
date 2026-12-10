"""Goal: verify search-to-cart quantities and amounts through Page Objects.
Precondition: seeded Toolshop is running; each scenario uses a fresh browser context.
Expected: one cart row, the requested quantity, and correct line and total amounts.
"""
from decimal import Decimal
import re

import pytest
from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.home_page import HomePage

pytestmark = [
    pytest.mark.bdd,
    pytest.mark.ui,
    pytest.mark.regression,
    pytest.mark.usefixtures("browser_name"),
]
scenarios("shopping.feature")


@given("a fresh shopper is on the catalogue", target_fixture="home")
def catalogue(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    return home


@when(parsers.parse('the shopper searches for "{keyword}"'))
def search(home, keyword):
    home.search(keyword)
    expect(home.search_completed).to_be_visible()


@when(parsers.parse('opens the product "{name}"'), target_fixture="product")
def product_details(home, name):
    product = home.open_product(name)
    expect(product.name).to_have_text(name)
    expect(product.unit_price).to_be_visible()
    return product


@when(parsers.parse("adds quantity {quantity:d} to the cart"), target_fixture="expected_amount")
def add_quantity(product, quantity):
    unit_price = Decimal(str(product.price()))
    product.add_to_cart(quantity)
    expect(product.cart_quantity).to_have_text(str(quantity))
    return unit_price * quantity


@when("opens the cart", target_fixture="cart")
def open_cart(product):
    return product.go_to_cart()


@then(parsers.parse('the cart contains "{name}" with quantity {quantity:d}'))
def cart_contents(cart, name, quantity):
    expect(cart.product_titles).to_have_count(1)
    expect(cart.product_titles.first).to_have_text(name)
    expect(cart.quantities.first).to_have_value(str(quantity))


@then(parsers.parse("the line amount equals the unit price times {quantity:d}"))
def line_amount(cart, expected_amount, quantity):
    assert quantity > 0
    expect(cart.line_prices).to_have_count(1)
    expect(cart.line_prices.first).to_have_text(re.compile(rf"^\s*\$\s*{re.escape(f"{expected_amount:.2f}")}\s*$"))
    assert Decimal(str(cart.line_totals()[0])) == expected_amount


@then("the cart total equals the expected line amount")
def cart_amount(cart, expected_amount):
    expect(cart.total).to_have_text(re.compile(rf"^\s*\$\s*{re.escape(f"{expected_amount:.2f}")}\s*$"))
    assert Decimal(str(cart.total_value())) == expected_amount
