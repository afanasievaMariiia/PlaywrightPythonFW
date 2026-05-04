"""
Home Loans HDFC Bank Page Object
"""
from playwright.sync_api import Page
from pages.base_page import BasePage
import time


class HDFCBlogsPage(BasePage):
    """Page Object for HDFC Banks Blog page"""
    
    # Locators
    BLOGS_LINK = "a:has-text('Blogs'), [href*='blogs']"
    DISCLAIMER_CONTINUE_BUTTON = "button:has-text('Continue'), a:has-text('Continue'), [role='button']:has-text('Continue')"
    SEARCH_ICON = "header [class*='search'], header .search-icon, header button[aria-label='Search']"
    SEARCH_INPUT = "header input[type='text'], header [role='searchbox'], input[placeholder*='Search']"
    
    def __init__(self, page: Page):
        """Initialize HDFC Blogs Page"""
        super().__init__(page)
    
    def click_blogs_link(self) -> None:
        """Click on Blogs link in header"""
        self.logger.info("Clicking on Blogs link")
        try:
            self.click_element(self.BLOGS_LINK)
        except Exception as e:
            self.logger.error(f"Failed to click Blogs link: {e}")
            raise
    
    def handle_disclaimer_popup(self) -> None:
        """Handle and close disclaimer popup"""
        self.logger.info("Handling disclaimer popup")
        time.sleep(1)  # Wait for popup to appear
        
        try:
            if self.is_visible(self.DISCLAIMER_CONTINUE_BUTTON):
                self.click_element(self.DISCLAIMER_CONTINUE_BUTTON)
                self.logger.info("Disclaimer popup closed")
                time.sleep(1)
            else:
                self.logger.warning("Disclaimer continue button not found")
        except Exception as e:
            self.logger.error(f"Failed to handle disclaimer popup: {e}")
    
    def click_search_icon(self) -> None:
        """Click on search icon in header"""
        self.logger.info("Clicking search icon")
        try:
            if self.is_visible(self.SEARCH_ICON):
                self.click_element(self.SEARCH_ICON)
                time.sleep(0.5)
            else:
                self.logger.warning("Search icon not found")
        except Exception as e:
            self.logger.error(f"Failed to click search icon: {e}")
    
    def enter_search_text(self, search_text: str) -> None:
        """Enter text in search field"""
        self.logger.info(f"Entering search text: {search_text}")
        try:
            if self.is_visible(self.SEARCH_INPUT):
                self.fill_text(self.SEARCH_INPUT, search_text)
                self.logger.info(f"Successfully entered '{search_text}' in search field")
            else:
                self.logger.warning("Search input field not found")
        except Exception as e:
            self.logger.error(f"Failed to enter search text: {e}")

