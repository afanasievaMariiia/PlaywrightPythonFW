# Playwright POM Framework - Quick Start Guide

## What is Page Object Model (POM)?

POM is a design pattern that:
- Organizes UI elements as "pages"
- Separates test logic from page interaction logic
- Makes tests more maintainable and readable
- Reduces code duplication

## Framework Architecture

```
┌─────────────────────────────────────────┐
│          Test Files (tests/)            │
│  ├─ test_hdfc_blogs.py                  │
│  └─ test_other.py                       │
└────────────────┬────────────────────────┘
                 │ imports
                 ▼
┌─────────────────────────────────────────┐
│        Page Objects (pages/)            │
│  ├─ base_page.py (BasePage)             │
│  ├─ hdfc_home_page.py (HDFCHomePage)   │
│  └─ hdfc_blogs_page.py (HDFCBlogsPage) │
└────────────────┬────────────────────────┘
                 │ inherits from
                 ▼
┌─────────────────────────────────────────┐
│         Utilities (utils/)              │
│  ├─ helpers.py (Helpers)                │
│  ├─ assertions                          │
│  └─ report generation                   │
└─────────────────────────────────────────┘
```

## File Descriptions

### 1. pages/base_page.py
```python
class BasePage:
    - Common methods for all pages
    - navigate_to()
    - click_element()
    - fill_text()
    - is_visible()
    - wait_for_element()
    - take_screenshot()
```

**Purpose**: Provide reusable methods to avoid code duplication

### 2. pages/hdfc_home_page.py
```python
class HDFCHomePage(BasePage):
    - HDFC home page specific locators
    - BLOGS_LINK locator
    - navigate_to_hdfc_home_loans()
    - click_blogs_link_in_header()
```

**Purpose**: Define HDFC home page specific elements and actions

### 3. pages/hdfc_blogs_page.py
```python
class HDFCBlogsPage(BasePage):
    - HDFC blogs page specific locators
    - handle_disclaimer_popup()
    - click_search_icon()
    - enter_search_text()
```

**Purpose**: Define HDFC blogs page specific elements and actions

### 4. tests/test_hdfc_blogs.py
```python
class TestHDFCBlogsNavigation:
    - test_navigate_to_homeloans_hdfc_click_blogs_search_maria()
    - test_hdfc_homepage_loads_correctly()
    - test_blogs_link_is_visible()
```

**Purpose**: Write actual test cases using page objects

### 5. utils/helpers.py
```python
class ReportHelper
class WaitHelper
class AssertionHelper
```

**Purpose**: Provide utility functions for reports, waits, and assertions

### 6. conftest.py
```python
@pytest.fixture(scope="session") browser
@pytest.fixture browser_context
@pytest.fixture page
```

**Purpose**: Provide pytest fixtures for browser and page management

### 7. pytest.ini
```ini
[pytest]
addopts = --html=reports/html/report.html
markers = smoke, regression, sanity
```

**Purpose**: Configure pytest behavior

## How to Use the Framework

### Step 1: Import Page Object in Test
```python
from pages.hdfc_home_page import HDFCHomePage

def test_something(page):
    home_page = HDFCHomePage(page)
```

### Step 2: Use Page Methods
```python
    home_page.navigate_to_hdfc_home_loans()
    home_page.click_blogs_link_in_header(browser_context)
```

### Step 3: Add Assertions
```python
from utils.helpers import AssertionHelper

AssertionHelper.assert_page_title(page, "home loan")
```

## Running Tests

### Basic Run
```bash
pytest tests/test_hdfc_blogs.py
```

### With HTML Report
```bash
pytest tests/test_hdfc_blogs.py --html=reports/html/report.html --self-contained-html
```

### With Allure Report
```bash
pytest tests/test_hdfc_blogs.py --alluredir=reports/allure-results
allure serve reports/allure-results
```

### Parallel Execution
```bash
pytest tests/ -n 4
```

### With Verbose Output
```bash
pytest tests/test_hdfc_blogs.py -v -s
```

## Creating a New Test

### 1. Create Page Object (if needed)
```python
# pages/my_new_page.py
from pages.base_page import BasePage

class MyNewPage(BasePage):
    # Locators
    MY_ELEMENT = "button:has-text('Click Me')"
    
    # Methods
    def click_my_element(self):
        self.click_element(self.MY_ELEMENT)
```

### 2. Create Test
```python
# tests/test_my_feature.py
import pytest
from pages.my_new_page import MyNewPage

@pytest.mark.smoke
def test_my_feature(page):
    my_page = MyNewPage(page)
    my_page.navigate_to("https://example.com")
    my_page.click_my_element()
    assert page.title() == "Expected Title"
```

### 3. Run Test
```bash
pytest tests/test_my_feature.py -v
```

## Key Locator Strategies

```python
# CSS Selectors
"button:has-text('Click')"           # Button with text
"header a"                            # Links in header
"[class*='search']"                   # Elements with 'search' in class
"input[type='text']"                  # Text input

# XPath
"//button[contains(text(), 'Click')]" # Button containing text
"//*[@class='search-icon']"           # Element with search-icon class

# Aria Labels
"[aria-label='Search']"               # Element with aria-label
"[role='searchbox']"                  # Element with role attribute
```

## Debugging

### Print Page Source
```python
print(page.content())
```

### Take Screenshot
```python
page.screenshot(path="debug.png")
```

### Enable Logging
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Pause Execution
```python
page.pause()  # Opens browser inspector
```

## Common Issues & Solutions

### Issue: Element not found
**Solution**: 
- Wait for element: `page.wait_for_selector()`
- Use explicit waits: `page.locator(selector).wait_for()`
- Check selector in browser dev tools

### Issue: Stale element reference
**Solution**: 
- Don't store locators, re-query in methods
- Use page.locator() instead of storing elements

### Issue: Test timeout
**Solution**: 
- Increase timeout in pytest.ini: `timeout = 600`
- Use explicit waits: `page.wait_for_load_state()`

## Tips & Best Practices

✅ DO:
- Keep locators in page objects
- Use meaningful method names
- Add logging for debugging
- Use explicit waits
- Take screenshots on failures
- Use page fixtures from conftest.py

❌ DON'T:
- Use sleep() excessively
- Mix page logic in test files
- Store element references
- Use overly complex selectors
- Hardcode URLs
- Ignore wait failures

## Next Steps

1. ✅ Framework is ready to use
2. Add more page objects for your application
3. Create comprehensive test suites
4. Generate reports
5. Integrate with CI/CD pipeline

## Support

For more information:
- Playwright Docs: https://playwright.dev/python/
- Pytest Docs: https://docs.pytest.org/
- POM Pattern: https://www.saucedemos.com/v1/

