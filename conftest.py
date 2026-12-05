from pathlib import Path
from uuid import uuid4

import allure
import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox", "edge"],
        help="Browser to run tests in",
    )

    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode",
    )


@pytest.fixture(scope="function")
def driver(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()

        if headless:
            options.add_argument("--headless")

        browser = webdriver.Chrome(options=options)

    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()

        if headless:
            options.add_argument("-headless")

        browser = webdriver.Firefox(options=options)

    elif browser_name == "edge":
        options = webdriver.EdgeOptions()

        if headless:
            options.add_argument("--headless")

        browser = webdriver.Edge(options=options)

    try:
        if headless:
            browser.set_window_size(1920, 1080)
        else:
            browser.maximize_window()

        yield browser

    finally:
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")

        if browser is not None:
            screenshots_dir = Path("reports/screenshots")
            screenshots_dir.mkdir(parents=True, exist_ok=True)

            filename = f"{item.name}_{uuid4().hex}.png"
            screenshot_path = screenshots_dir / filename

            screenshot = browser.get_screenshot_as_png()
            screenshot_path.write_bytes(screenshot)

            allure.attach(
                screenshot,
                name=item.name,
                attachment_type=allure.attachment_type.PNG,
            )
