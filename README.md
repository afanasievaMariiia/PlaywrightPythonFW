# Playwright Python Framework - Page Object Model (POM)

A comprehensive Playwright Python testing framework using Page Object Model design pattern.

## Project Structure

```
PyCharmMCPProject/
├── pages/                          # Page Object Model directory
│   ├── __init__.py
│   ├── base_page.py               # Base class for all pages
│   ├── hdfc_home_page.py          # HDFC Home page object
│   └── hdfc_blogs_page.py         # HDFC Blogs page object
│
├── tests/                         # Test cases directory
│   ├── __init__.py
│   └── test_hdfc_blogs.py         # Test suite for HDFC blogs
│
├── utils/                         # Utilities directory
│   ├── __init__.py
│   └── helpers.py                 # Helper functions & utilities
│
├── reports/                       # Reports directory
│   ├── html/                      # HTML reports
│   ├── allure-results/            # Allure reports
│   ├── screenshots/               # Test screenshots
│   └── pytest.log                 # Test logs
│
├── conftest.py                    # Pytest configuration & fixtures
├── pytest.ini                     # Pytest configuration file
├── requirements.txt               # Project dependencies
└── README.md                      # This file
```

## Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Playwright Browsers

```bash
playwright install chromium
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run tests with HTML report
```bash
pytest --html=reports/html/report.html --self-contained-html
```

### Run tests with Allure report
```bash
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

### Run specific test file
```bash
pytest tests/test_hdfc_blogs.py -v
```

### Run specific test function
```bash
pytest tests/test_hdfc_blogs.py::TestHDFCBlogsNavigation::test_navigate_to_homeloans_hdfc_click_blogs_search_maria -v
```

### Run tests with specific markers
```bash
pytest -m smoke
pytest -m regression
```

### Run tests in parallel (using pytest-xdist)
```bash
pytest -n 4
```

### Run tests with verbose output
```bash
pytest -v -s
```

## Framework Features

### 1. **Page Object Model (POM)**
   - `BasePage`: Base class with common methods
   - Page-specific classes inheriting from BasePage
   - Centralized locators and methods

### 2. **Fixtures (conftest.py)**
   - `playwright_instance`: Session-level Playwright instance
   - `browser`: Session-level browser instance
   - `browser_context`: Function-level browser context
   - `page`: Function-level page instance
   - `test_setup_teardown`: Automatic setup/teardown for each test

### 3. **Utilities**
   - `ReportHelper`: Report directory management
   - `WaitHelper`: Wait timeout configurations
   - `AssertionHelper`: Custom assertion methods

### 4. **Pytest Configuration (pytest.ini)**
   - HTML report generation
   - Allure report configuration
   - Test markers (smoke, regression, sanity, slow)
   - Logging configuration
   - Test timeout settings

### 5. **Reporting**
   - HTML Reports: `reports/html/report.html`
   - Allure Reports: `reports/allure-results/`
   - Screenshots: `reports/screenshots/`
   - Logs: `reports/pytest.log`

## Page Object Model Example

### BasePage (base_page.py)
```python
class BasePage:
    def __init__(self, page: Page):
        self.page = page
    
    def navigate_to(self, url: str):
        self.page.goto(url)
    
    def click_element(self, locator: str):
        self.page.locator(locator).click()
```

### Specific Page (hdfc_home_page.py)
```python
class HDFCHomePage(BasePage):
    BLOGS_LINK = "header a:has-text('Blogs')"
    
    def click_blogs_link(self):
        self.click_element(self.BLOGS_LINK)
```

### Test File (test_hdfc_blogs.py)
```python
def test_navigate_blogs(page: Page):
    home_page = HDFCHomePage(page)
    home_page.navigate_to_hdfc_home_loans()
    home_page.click_blogs_link()
```

## Best Practices

1. **Locator Strategy**: Use CSS selectors or XPath for element identification
2. **Waits**: Use explicit waits (wait_for_element, wait_for_load_state)
3. **Logging**: Enable logging for debugging and reporting
4. **Screenshots**: Capture screenshots on test failures
5. **Assertions**: Use AssertionHelper for consistent assertions
6. **POM**: Keep locators and methods in page objects, not in tests

## Dependencies

- **pytest**: Testing framework
- **playwright**: Browser automation
- **pytest-html**: HTML report generation
- **pytest-xdist**: Parallel test execution
- **allure-pytest**: Allure report generation

## Configuration Files

### pytest.ini
Contains pytest configuration:
- Test discovery patterns
- Markers definition
- Report paths
- Logging settings

### conftest.py
Contains pytest fixtures:
- Playwright browser management
- Page fixtures
- Setup/teardown hooks

## Extending the Framework

### Adding a New Page Object
1. Create a new class in `pages/` inheriting from `BasePage`
2. Define locators as class attributes
3. Create methods for page interactions
4. Add to `pages/__init__.py`

### Adding a New Test Suite
1. Create a new file in `tests/` with `test_` prefix
2. Use pytest classes and functions
3. Import page objects and helpers
4. Run tests with pytest

## Troubleshooting

### Playwright not found
```bash
playwright install chromium
```

### Reports not generated
```bash
mkdir -p reports/html reports/allure-results reports/screenshots
```

### Tests timing out
Increase timeout in pytest.ini:
```ini
timeout = 600
```

## License

This framework is for educational and testing purposes.

