import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


@pytest.mark.regression
def test_cart_line_price_equals_unit_price_times_quantity(page):
    """Goal: verify that the cart calculates the line price correctly.
    Precondition: the cart is empty and Combination Pliers is available.
    Expected: the line price equals the unit price times the quantity.
    """
    quantity = 2
    product = HomePage(page).open().open_product("Combination Pliers")
    unit_price = product.price()

    product.add_to_cart(quantity=quantity)
    expect(product.cart_quantity).to_have_text(str(quantity))

    cart = product.go_to_cart()
    expect(cart.product_titles).to_have_text(["Combination Pliers"])

    assert cart.line_totals() == [pytest.approx(unit_price * quantity)]


@pytest.mark.regression
def test_cart_continue_shopping_returns_to_product_list(page):
    """Goal: verify that the shopper can return to the catalogue from the cart.
    Precondition: the cart contains one product.
    Expected: the product list is visible after clicking Continue Shopping.
    """
    product = HomePage(page).open().open_product("Combination Pliers")
    product.add_to_cart()
    expect(product.cart_quantity).to_have_text("1")

    cart = product.go_to_cart()
    expect(cart.product_titles).to_have_text(["Combination Pliers"])
    cart.continue_shopping.click()

    expect(HomePage(page).product_names.first).to_be_visible()