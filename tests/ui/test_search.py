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