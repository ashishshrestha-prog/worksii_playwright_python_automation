import pytest
import os
from datetime import datetime
from fixtures.app_fixtures import browser, context, page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture screenshot on test failure"""
    outcome = yield
    rep = outcome.get_result()
    
    # Take screenshot on test failure
    if rep.failed and call.when == "call":
        # Get the page fixture from the test
        page = item.funcargs.get('page')
        if page:
            screenshots_dir = "screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)
            
            test_name = item.name
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{test_name}_FAILED_{timestamp}.png"
            filepath = os.path.join(screenshots_dir, filename)
            
            try:
                page.screenshot(path=filepath)
                print(f"\n✓ Screenshot saved: {filepath}")
            except Exception as e:
                print(f"\n✗ Failed to take screenshot: {e}")