import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_product_add_quantity_three_updates_cart_badge(page):
    """Goal: verify that the selected quantity is added to the cart.
    Precondition: Claw Hammer is available and the cart is empty.
    Expected: the cart badge displays 3.
    """
    product = HomePage(page).open().open_product("Claw Hammer")
    expect(product.name).to_have_text("Claw Hammer")

    product.add_to_cart(quantity=3)

    expect(product.cart_quantity).to_have_text("3")


@pytest.mark.regression
def test_product_add_to_cart_shows_success_message(page):
    """Goal: verify the feedback after adding a product to the cart.
    Precondition: Combination Pliers is available.
    Expected: the success notification confirms that the product was added.
    """
    product = HomePage(page).open().open_product("Combination Pliers")

    product.add_to_cart()

    expect(product.toast.first).to_have_text("Product added to shopping cart.")