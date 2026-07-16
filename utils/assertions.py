def assert_login_page_visible(page):
    assert page.locator('xpath=//input[@id="fullName"]').is_visible()
    assert page.locator('xpath=//input[@name="password"]').is_visible()
    assert page.locator('xpath=//button[text()="Login"]').is_visible()