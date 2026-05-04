import pytest
from playwright.sync_api import sync_playwright, BrowserContext, Page
import logging


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@pytest.fixture(scope="session")
def playwright_instance():
    """Create a Playwright instance for the session"""
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance):
    """Launch browser for the session"""
    browser = playwright_instance.chromium.launch(headless=False)
    yield browser
    browser.close()


@pytest.fixture
def browser_context(browser) -> BrowserContext:
    """Create a new browser context for each test"""
    context = browser.new_context()
    logger.info("Browser context created")
    yield context
    context.close()
    logger.info("Browser context closed")


@pytest.fixture
def page(browser_context) -> Page:
    """Create a new page for each test"""
    page = browser_context.new_page()
    logger.info("New page created")
    yield page
    page.close()
    logger.info("Page closed")


@pytest.fixture(autouse=True)
def test_setup_teardown(request):
    """Setup and teardown for each test"""
    logger.info(f"Starting test: {request.node.name}")
    yield
    logger.info(f"Finished test: {request.node.name}")

