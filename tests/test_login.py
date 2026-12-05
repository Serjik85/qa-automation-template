from qa_automation_practice.pages.login_page import LoginPage
from qa_automation_practice.settings import TEST_PASSWORD, TEST_USERNAME


def test_login_page_title(driver):
    login_page = LoginPage(driver)
    login_page.open_page()

    assert login_page.get_title() == "Swag Labs"


def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.open_page()
    login_page.login(TEST_USERNAME, TEST_PASSWORD)

    assert driver.current_url.endswith("/inventory.html")
