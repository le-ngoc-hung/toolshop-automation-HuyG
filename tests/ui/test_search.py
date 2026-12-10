import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_search_keyword_shows_only_matching_products(page):
    """Goal: search filters the grid.
    Precondition: none.
    Expected: the caption shows the keyword and every product name contains it.
    """
    home = HomePage(page).open().search("pliers")

    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("pliers")

    names = home.product_names.all_inner_texts()
    assert names, "Search returned no products"
    assert all("pliers" in name.lower() for name in names), names


@pytest.mark.regression
def test_search_unknown_keyword_shows_no_results_message(page):
    """Goal: verify the empty search state.
    Precondition: the search keyword matches no products.
    Expected: the no-results message appears and no product cards remain.
    """
    home = HomePage(page).open().search("zzz-no-such-tool")

    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


@pytest.mark.regression
@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_sort_by_price_orders_products(page, order):
    """Goal: verify sorting by price in both directions.
    Precondition: the catalogue contains products.
    Expected: displayed prices follow the selected order.
    """
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()

    home.sort_by(order)
    expect(home.sorting_completed).to_be_visible()

    prices = home.prices()
    assert prices, "The sorted catalogue has no prices"
    assert prices == sorted(prices, reverse=order.endswith("desc")), prices


@pytest.mark.regression
def test_catalogue_next_page_shows_other_products(page, api):
    """Goal: verify that the next page shows other products.
    Precondition: the catalogue has more than one page.
    Expected: the first product on the next page differs from the first page.
    """
    response = api.get("/products", params={"page": 1})
    assert response.ok, f"Product API returned {response.status}"

    metadata = response.json()
    assert metadata["total"] > metadata["per_page"], "The catalogue has only one page"

    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    first_product = home.product_names.first.inner_text()

    home.go_to_next_page()
    expect(home.product_names.first).not_to_have_text(first_product)