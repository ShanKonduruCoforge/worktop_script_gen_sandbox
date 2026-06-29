# Shopify Catalog Navigation Performance Test

## Overview
This repository contains a Python Playwright + pytest automation test for validating the navigation performance from the Shopify demo homepage to the Catalog page.

## Test Case: shopify_tc001_2906v1
**Objective:** Verify that navigation from homepage to Catalog page completes within 2 seconds with all expected elements loaded.

## Prerequisites
- Python 3.8+
- pip (Python package manager)

## Installation

1. Install required dependencies:
```bash
pip install pytest pytest-playwright playwright
```

2. Install Playwright browsers:
```bash
playwright install chromium
```

## Project Structure
```
.
├── conftest.py                              # Pytest + Playwright fixtures
├── pytest.ini                               # Pytest configuration
├── pages/
│   ├── __init__.py
│   ├── home_page.py                        # HomePage page object
│   └── catalog_page.py                     # CatalogPage page object
├── tests/
│   ├── __init__.py
│   └── test_shopify_navigation_performance.py  # Main test file
├── page_locators/                          # DOM selector documentation
│   ├── step_001.json
│   ├── step_002.json
│   ├── step_003.json
│   └── step_004.json
├── screenshots/                            # Test execution screenshots
└── CHANGELOG.txt                           # Generation history
```

## Running Tests

### Run all tests (headless, default):
```bash
pytest
```

### Run with headed browser (visible):
```bash
pytest --headed --slowmo=200
```

### Run specific test:
```bash
pytest tests/test_shopify_navigation_performance.py
```

### Run with verbose output:
```bash
pytest -v
```

### Run with different browser:
```bash
pytest --browser firefox
pytest --browser webkit
```

## Environment Variables

### Optional Configuration:
- `BASE_URL` — Base URL for the application (default: `https://sauce-demo.myshopify.com`)

Example:
```bash
export BASE_URL="https://sauce-demo.myshopify.com"
pytest
```

## Test Steps

1. **Navigate to homepage** — Loads https://sauce-demo.myshopify.com/
2. **Locate Catalog link** — Verifies 'Catalog' link is visible in navigation menu
3. **Click Catalog link** — Initiates navigation to catalog page
4. **Start timer** — Records navigation start time
5. **Wait for page load** — Waits for Catalog page to fully load with product listings
6. **Stop timer and validate** — Ensures navigation completed within 2 seconds

## Assertions

Each step includes mandatory Playwright `expect()` assertions:
- Step 1: `expect(page).to_have_url(base_url + "/")`
- Step 2: `expect(catalog_link).to_be_visible()`
- Step 3: `expect(page).to_have_url(base_url + "/collections/all")`
- Step 5: `expect(catalog_page.get_products_heading()).to_be_visible()`
- Step 6: `assert navigation_time <= 2.0`

## Screenshots

All test execution screenshots are saved to the `screenshots/` directory with the naming pattern: `step_NNN_<action>.png`

## Tracing

Playwright traces are retained on failure (configured in `pytest.ini`). To view traces:
```bash
playwright show-trace <trace-file.zip>
```

## CI/CD Integration

The test is designed to run headless in CI environments. No additional flags are required for CI execution:
```bash
pytest --browser chromium --tracing retain-on-failure
```

## Page Object Model (POM)

This test follows the Page Object Model pattern:
- **HomePage** (`pages/home_page.py`) — Encapsulates homepage interactions
- **CatalogPage** (`pages/catalog_page.py`) — Encapsulates catalog page interactions

## Locator Documentation

The `page_locators/` directory contains JSON files documenting the actual DOM selectors used during test execution, captured from live Playwright MCP tool interactions.

## Support

For issues or questions, refer to the Playwright documentation:
- [Playwright Python](https://playwright.dev/python/)
- [pytest-playwright](https://github.com/microsoft/playwright-pytest)
