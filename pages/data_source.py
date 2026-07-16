from pages.base_page import BasePage
from playwright.sync_api import expect

class DataSourcePage(BasePage):
    def open(self):
        # Click on Data Source link using semantic role selector
        self.click_by_role("link", "Data Source")
        self.page.wait_for_url("**/data-source", timeout=30000)
        
        # Verify Data Sources heading is visible
        expect(self.page.get_by_role("heading", name="Data Sources")).to_be_visible()

    def click_sheets_tab(self):
        """Click on the Sheets tab"""
        self.click_by_role("tab", "Sheets")
        self.page.wait_for_load_state("domcontentloaded")
