"""
Test suite for HDFC Home Loans Blog functionality
"""
import pytest
import time
import logging
from playwright.sync_api import Page, BrowserContext
from pages.hdfc_home_page import HDFCHomePage
from pages.hdfc_blogs_page import HDFCBlogsPage
from utils.helpers import ReportHelper, AssertionHelper


logger = logging.getLogger(__name__)


@pytest.mark.smoke
@pytest.mark.regression
class TestHDFCBlogsNavigation:
    """Test cases for HDFC Blogs navigation"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup before each test"""
        ReportHelper.ensure_report_directories()
        yield
    
    def test_navigate_to_homeloans_hdfc_click_blogs_search_maria(
        self, 
        page: Page, 
        browser_context: BrowserContext
    ):
        """
        Test scenario:
        1. Navigate to https://homeloans.hdfc.bank.in/
        2. Click on Blogs link in header
        3. Switch to newly opened window
        4. Handle Disclaimer popup
        5. Click search icon and enter "Maria"
        6. Wait 5 seconds
        """
        # Step 1: Navigate to HDFC Home Loans
        home_page = HDFCHomePage(page)
        home_page.navigate_to_hdfc_home_loans()
        
        # Verify page title
        AssertionHelper.assert_page_title(page, "home loan")
        logger.info("✓ Successfully navigated to HDFC Home Loans")
        
        # Step 2 & 3: Click Blogs link and get new page
        new_page = home_page.click_blogs_link_in_header(browser_context)
        
        # Initialize Blogs page with new page
        blogs_page = HDFCBlogsPage(new_page)
        logger.info("✓ Successfully switched to new page/tab")
        
        # Step 4: Handle Disclaimer popup
        blogs_page.handle_disclaimer_popup()
        logger.info("✓ Disclaimer popup handled")
        
        # Step 5: Click search icon and enter "Maria"
        blogs_page.click_search_icon()
        blogs_page.enter_search_text("Maria")
        logger.info("✓ Successfully entered 'Maria' in search field")
        
        # Step 6: Wait for 5 seconds
        time.sleep(5)
        
        # Take screenshot for report
        screenshot_path = ReportHelper.get_screenshot_path("hdfc_blogs_search_maria")
        new_page.screenshot(path=screenshot_path)
        logger.info(f"✓ Screenshot saved: {screenshot_path}")
        
        logger.info("✓ Test completed successfully")
    
    def test_hdfc_homepage_loads_correctly(self, page: Page):
        """
        Test HDFC Homepage loads correctly
        """
        home_page = HDFCHomePage(page)
        home_page.navigate_to_hdfc_home_loans()
        
        # Verify page is loaded
        url = page.url
        assert "homeloans.hdfc.bank.in" in url, "Wrong page loaded"
        
        logger.info("✓ HDFC Homepage loaded correctly")
    
    def test_blogs_link_is_visible(self, page: Page):
        """
        Test that Blogs link is visible on homepage
        """
        home_page = HDFCHomePage(page)
        home_page.navigate_to_hdfc_home_loans()
        
        # Check if Blogs link is visible
        is_visible = AssertionHelper.assert_element_visible(page, home_page.BLOGS_LINK)
        assert is_visible, "Blogs link is not visible"
        
        logger.info("✓ Blogs link is visible on homepage")

