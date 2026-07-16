import time
from config.settings import APP_USERNAME, APP_PASSWORD
from pages.login_page import LoginPage
from utils.assertions import assert_login_page_visible
from utils.logger import get_logger

logger = get_logger(__name__)

def test_login(page):
    login_page = LoginPage(page)
    login_page.open()
    assert_login_page_visible(page)
    logger.info("Login page opened successfully")
    login_page.login(APP_USERNAME, APP_PASSWORD)
    page.wait_for_timeout(5000)
    logger.info("Login action performed")