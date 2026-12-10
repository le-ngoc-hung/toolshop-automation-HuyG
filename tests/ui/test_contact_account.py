import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.contact_page import ContactPage

pytestmark = pytest.mark.ui

MESSAGE = "Automated test message that is long enough to pass validation."


@pytest.mark.smoke
def test_contact_empty_form_shows_subject_required(page):
    """Goal: verify that an empty contact form is rejected.
    Precondition: the contact form is open and its fields are empty.
    Expected: the form displays the required-subject error.
    """
    contact = ContactPage(page).open()
    contact.submit()

    expect(contact.errors).to_contain_text(["Subject is required"])


@pytest.mark.regression
def test_contact_attachment_with_content_is_rejected(page, tmp_path):
    """Goal: verify that the contact form rejects a non-empty attachment.
    Precondition: the form fields are valid and the attached text file contains data.
    Expected: the form displays exactly one error, 'File should be empty.'.
    """
    attachment = tmp_path / "note.txt"
    attachment.write_text("not empty", encoding="utf-8")

    contact = ContactPage(page).open().fill_form(
        "QA",
        "Bot",
        "qa@example.com",
        "webmaster",
        MESSAGE,
    )
    contact.attach(attachment).submit()

    expect(contact.errors).to_have_text(["File should be empty."])


@pytest.mark.regression
def test_account_logged_in_user_sees_own_name(logged_in_page):
    """Goal: verify that the account page recognizes the signed-in user.
    Precondition: the QA Bot account is signed in using saved browser state.
    Expected: the heading reads 'My account' and the user menu shows 'QA Bot'.
    """
    account = AccountPage(logged_in_page).open()

    expect(account.title).to_have_text("My account")
    expect(account.nav_menu).to_contain_text("QA Bot")