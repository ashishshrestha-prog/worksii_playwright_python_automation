from config.settings import APP_USERNAME, APP_PASSWORD
from pages.login_page import LoginPage
from pages.data_source import DataSourcePage
from utils.assertions import assert_login_page_visible
from utils.logger import get_logger
logger = get_logger(__name__)

def test_login_and_open_data_source(page):
    login_page = LoginPage(page)
    login_page.open()
    assert_login_page_visible(page)
    logger.info('Login page opened successfully')
    login_page.login(APP_USERNAME, APP_PASSWORD)
    logger.info('Login action performed')
    data_source_page = DataSourcePage(page)
    data_source_page.open()
    page.wait_for_timeout(5000)
    logger.info('Data Source page opened successfully')
    
    # Click on Sheets tab
    data_source_page.click_sheets_tab()
    logger.info('Sheets tab clicked successfully')
