import pytest  # type: ignore[import]
from playwright.sync_api import sync_playwright  # type: ignore[import]
from config.settings import HEADLESS, SLOW_MO, TIMEOUT

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS, slow_mo=SLOW_MO,channel="chrome")
        # browser = p.chromium.launch(channel="chrome")

        yield browser
        browser.close()

@pytest.fixture(scope="function")
def context(browser):
    context = browser.new_context(ignore_https_errors=True)
    context.set_default_timeout(TIMEOUT)
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page
    page.close()