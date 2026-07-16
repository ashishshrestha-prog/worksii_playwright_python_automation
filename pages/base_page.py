import os
from datetime import datetime

class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, url):
        self.page.goto(url)

    def fill(self, locator, value):
        self.page.locator(locator).fill(value)

    def click(self, locator):
        self.page.locator(locator).click()

    def wait_for_visible(self, locator, timeout=10000):
        self.page.locator(locator).wait_for(state="visible", timeout=timeout)

    # def take_screenshot(self, filename=None):
    #     """Take a screenshot and save to screenshots folder"""
    #     screenshots_dir = "screenshots"
    #     os.makedirs(screenshots_dir, exist_ok=True)
        
    #     if filename is None:
    #         timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    #         filename = f"screenshot_{timestamp}.png"
        
    #     filepath = os.path.join(screenshots_dir, filename)
    #     self.page.screenshot(path=filepath)
    #     return filepath
    
    def take_screenshot(self, filename=None):
        """Take a screenshot and replace the previous screenshot."""

        screenshots_dir = "screenshots"
        os.makedirs(screenshots_dir, exist_ok=True)

        if filename is None:
            filename = "failed_test.png"

        filepath = os.path.join(screenshots_dir, filename)

        self.page.screenshot(
            path=filepath,
            full_page=True
        )

        return filepath

    def click_by_role(self, role, name):
        """Click element by accessibility role - semantic approach"""
        self.page.get_by_role(role, name=name).click()

    def wait_for_role_visible(self, role, name, timeout=10000):
        """Wait for element with given role to be visible"""
        self.page.get_by_role(role, name=name).wait_for(state="visible", timeout=timeout)