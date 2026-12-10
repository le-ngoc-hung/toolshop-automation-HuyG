import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.ui
@pytest.mark.smoke
def test_catalogue_open_homepage_shows_products(page):
    """Goal: Verify that the catalogue displays products.
    Precondition: Toolshop is running.
    Expected: At least one product name is visible.
    """
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()