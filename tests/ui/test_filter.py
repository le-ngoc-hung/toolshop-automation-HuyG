import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_filter_category_hammer_shows_only_hammers(page):
    """Goal: verify that selecting Hammer filters the catalogue.
    Precondition: the Hammer category contains products.
    Expected: the catalogue displays products whose names contain "hammer".
    """
    home = HomePage(page).open().filter_by_category("Hammer")
    expect(home.filter_completed).to_be_visible()

    names = home.product_names.all_inner_texts()
    assert names, "The Hammer filter returned no products"
    assert all("hammer" in name.lower() for name in names), names


def test_price_slider_max_20_shows_only_products_up_to_20(page):
    """Goal: verify that lowering the price slider limits displayed prices.
    Precondition: the maximum price starts at 100.
    Expected: after four PageDown presses, the maximum is 20 and all prices are at most 20.
    """
    home = HomePage(page).open()
    expected_names = home.lower_max_price(presses=4)

    expect(home.price_slider_max).to_have_attribute("aria-valuenow", "20")
    expect(home.product_names).to_have_text(expected_names)

    prices = home.prices()
    assert prices, "The price filter returned no products"
    assert all(price <= 20 for price in prices), prices