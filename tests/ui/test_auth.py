import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
@pytest.mark.regression
def test_login_unknown_email_shows_invalid_credentials(page):
    """Goal: verify that login rejects an unknown email address.
    Precondition: the email address has no registered account.
    Expected: an invalid-credentials message appears and the login page stays open.
    """
    login = LoginPage(page).open()
    login.login("nobody-here@example.com", "Wrong-Password-123")

    expect(login.error).to_contain_text("Invalid email or password")
    expect(page).to_have_url(re.compile(r"/auth/login$"))


@pytest.mark.regression
def test_login_empty_form_shows_required_errors(page):
    """Goal: verify that both login fields are required.
    Precondition: the login form is open and both fields are empty.
    Expected: the email and password fields each show a required-field error.
    """
    login = LoginPage(page).open()
    login.submit_button.click()

    expect(login.email_error).to_have_text("Email is required")
    expect(login.password_error).to_have_text("Password is required")