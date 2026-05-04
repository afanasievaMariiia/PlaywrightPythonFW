"""
HDFC Home Loans Landing Page Object
"""
from playwright.sync_api import Page, BrowserContext
from pages.base_page import BasePage
import logging


logger = logging.getLogger(__name__)


class HDFCHomePage(BasePage):
    """Page Object for HDFC Home Loans landing page"""
    
    # Locators
    BLOGS_LINK = "header a:has-text('Blogs'), [role='navigation'] a:has-text('Blogs')"
    HEADER = "header"
    
    def __init__(self, page: Page):
        """Initialize HDFC Home Page"""
        super().__init__(page)
    
    def navigate_to_hdfc_home_loans(self) -> None:
        """Navigate to HDFC Home Loans website"""
        url = "https://homeloans.hdfc.bank.in/"
        self.logger.info(f"Navigating to HDFC Home Loans: {url}")
        self.navigate_to(url)
        self.wait_for_load("networkidle")
    
    def click_blogs_link_in_header(self, browser_context: BrowserContext):
        """Click on Blogs link and handle new window/tab"""
        self.logger.info("Clicking on Blogs link in header")
        
        try:
            # Check if Blogs link is visible
            if not self.is_visible(self.BLOGS_LINK):
                # Try alternative selector
                self.BLOGS_LINK = "header a, [role='navigation'] a"
            
            # Expect new page when clicking the link
            with browser_context.expect_page() as new_page_info:
                self.click_element(self.BLOGS_LINK)
            
            new_page = new_page_info.value
            new_page.wait_for_load_state("networkidle")
            self.logger.info("New page/tab opened successfully")
            return new_page
            
        except Exception as e:
            self.logger.error(f"Failed to click Blogs link: {e}")
            raise

