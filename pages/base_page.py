"""
Base Page class for all page objects to inherit from
"""
from playwright.sync_api import Page
import logging


logger = logging.getLogger(__name__)


class BasePage:
    """Base Page class containing common methods for all pages"""
    
    def __init__(self, page: Page):
        """
        Initialize BasePage
        
        Args:
            page: Playwright Page instance
        """
        self.page = page
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def navigate_to(self, url: str) -> None:
        """Navigate to a specific URL"""
        self.logger.info(f"Navigating to: {url}")
        self.page.goto(url)
    
    def wait_for_load(self, state: str = "networkidle") -> None:
        """Wait for page to load"""
        self.logger.info(f"Waiting for page load state: {state}")
        self.page.wait_for_load_state(state)
    
    def get_page_title(self) -> str:
        """Get page title"""
        title = self.page.title()
        self.logger.info(f"Page title: {title}")
        return title
    
    def get_page_url(self) -> str:
        """Get current page URL"""
        url = self.page.url
        self.logger.info(f"Current URL: {url}")
        return url
    
    def click_element(self, locator: str) -> None:
        """Click on an element"""
        self.logger.info(f"Clicking element: {locator}")
        self.page.locator(locator).click()
    
    def fill_text(self, locator: str, text: str) -> None:
        """Fill text in an input field"""
        self.logger.info(f"Filling text '{text}' in locator: {locator}")
        self.page.locator(locator).fill(text)
    
    def get_text(self, locator: str) -> str:
        """Get text from an element"""
        text = self.page.locator(locator).inner_text()
        self.logger.info(f"Text from {locator}: {text}")
        return text
    
    def is_visible(self, locator: str) -> bool:
        """Check if element is visible"""
        is_visible = self.page.locator(locator).is_visible()
        self.logger.info(f"Element {locator} visibility: {is_visible}")
        return is_visible
    
    def wait_for_element(self, locator: str, timeout: int = 5000) -> None:
        """Wait for element to be visible"""
        self.logger.info(f"Waiting for element: {locator}")
        self.page.locator(locator).wait_for(timeout=timeout)
    
    def take_screenshot(self, path: str) -> None:
        """Take a screenshot"""
        self.logger.info(f"Taking screenshot: {path}")
        self.page.screenshot(path=path)

