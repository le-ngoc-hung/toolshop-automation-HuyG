import re

import pytest
from playwright.sync_api import expect

from pages.home_page import PRODUCT_LIST, HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]

EMPTY_PAGE = {
    "current_page": 1,
    "data": [],
    "from": None,
    "last_page": 1,
    "per_page": 9,
    "to": None,
    "total": 0,
}


def test_home_without_images_still_lists_products(page):
    """Goal: verify that the catalogue remains usable when images are blocked.
    Precondition: image requests are interrupted before the catalogue opens.
    Expected: at least one image request is blocked and a product name is visible.
    """
    blocked_images = []

    def block_image(route):
        blocked_images.append(route.request.url)
        route.abort()

    page.route(re.compile(r"\.(png|jpe?g|webp|avif|svg)(\?.*)?$"), block_image)
    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()
    assert blocked_images, "No image request was blocked"


def test_home_with_empty_product_list_shows_no_results(page):
    """Goal: verify that the catalogue shows an empty state.
    Precondition: the product-list API returns an empty page.
    Expected: the no-results message is visible and the catalogue shows zero products.
    """
    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(status=200, json=EMPTY_PAGE),
    )
    home = HomePage(page).open()

    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


def test_home_when_product_api_fails_page_stays_usable(page):
    """Goal: verify that the catalogue remains usable when the product API fails.
    Precondition: the product-list API returns HTTP 500.
    Expected: the search field remains editable and the catalogue shows zero products.
    """
    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(status=500, json={}),
    )
    home = HomePage(page).open()

    expect(home.search_box).to_be_editable()
    expect(home.product_names).to_have_count(0)