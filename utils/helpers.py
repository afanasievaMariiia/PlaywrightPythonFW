"""
Utility functions and helpers
"""
import logging
import os
from datetime import datetime


logger = logging.getLogger(__name__)


class ReportHelper:
    """Helper class for report generation"""
    
    @staticmethod
    def ensure_report_directories() -> None:
        """Ensure all report directories exist"""
        directories = [
            "reports/html",
            "reports/allure-results",
            "reports/screenshots"
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
            logger.info(f"Report directory created/verified: {directory}")
    
    @staticmethod
    def get_screenshot_path(test_name: str) -> str:
        """Generate screenshot path with timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"reports/screenshots/{test_name}_{timestamp}.png"
        return path


class WaitHelper:
    """Helper class for wait operations"""
    
    @staticmethod
    def get_default_timeout() -> int:
        """Get default timeout in milliseconds"""
        return 5000
    
    @staticmethod
    def get_long_timeout() -> int:
        """Get long timeout in milliseconds"""
        return 10000


class AssertionHelper:
    """Helper class for assertion operations"""
    
    @staticmethod
    def assert_element_visible(page, locator: str) -> bool:
        """Assert that element is visible"""
        is_visible = page.locator(locator).is_visible()
        assert is_visible, f"Element with locator '{locator}' is not visible"
        return True
    
    @staticmethod
    def assert_element_contains_text(page, locator: str, expected_text: str) -> bool:
        """Assert that element contains expected text"""
        actual_text = page.locator(locator).inner_text()
        assert expected_text.lower() in actual_text.lower(), \
            f"Element text '{actual_text}' does not contain '{expected_text}'"
        return True
    
    @staticmethod
    def assert_page_url(page, expected_url: str) -> bool:
        """Assert current page URL"""
        current_url = page.url
        assert expected_url.lower() in current_url.lower(), \
            f"Expected URL '{expected_url}' not found in '{current_url}'"
        return True
    
    @staticmethod
    def assert_page_title(page, expected_title: str) -> bool:
        """Assert page title"""
        actual_title = page.title()
        assert expected_title.lower() in actual_title.lower(), \
            f"Expected title '{expected_title}' not found in '{actual_title}'"
        return True

