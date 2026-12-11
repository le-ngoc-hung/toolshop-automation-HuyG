import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_header_labels_are_spelled_correctly(page):
    """Goal: verify the displayed labels of key navigation controls.
    Precondition: the Toolshop home page is available.
    Expected: the contact link reads "Contact" and the search button reads "Search".
    """
    home = HomePage(page).open()

    expect(home.nav_contact).to_have_text("Contact")
    expect(home.search_button).to_have_text("Search")


def test_footer_github_link_opens_in_new_tab(page, github_repository_url):
    """Goal: verify that the footer GitHub link opens in a new tab.
    Precondition: the Toolshop catalogue is open.
    Expected: the new tab opens the Toolshop repository and the catalogue stays visible.
    """
    home = HomePage(page).open()
    github_tab = home.open_github_in_new_tab()

    try:
        expect(github_tab).to_have_url(
            re.compile(rf"^{re.escape(github_repository_url)}/?$")
        )
        expect(home.product_names.first).to_be_visible()
    finally:
        github_tab.close()