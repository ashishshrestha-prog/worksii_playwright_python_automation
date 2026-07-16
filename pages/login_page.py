from config.settings import BASE_URL
from pages.base_page import BasePage
from playwright.sync_api import expect

class LoginPage(BasePage):
    USERNAME_INPUT = 'xpath=//input[@id="fullName"]'
    PASSWORD_INPUT = 'xpath=//input[@name="password"]'
    LOGIN_BUTTON = 'xpath=//button[text()="Login"]'

    def open(self):
        self.goto(f"{BASE_URL}/login")
        self.page.wait_for_load_state("domcontentloaded")

    def login(self, username, password):
        self.wait_for_visible(self.USERNAME_INPUT)
        self.wait_for_visible(self.PASSWORD_INPUT)
        self.wait_for_visible(self.LOGIN_BUTTON)

        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)

        with self.page.expect_navigation(url="**/dashboard", timeout=50000):
            self.click(self.LOGIN_BUTTON)

        # Use semantic selector for Dashboard heading
        expect(self.page.get_by_role("heading", name="Dashboard")).to_be_visible()
