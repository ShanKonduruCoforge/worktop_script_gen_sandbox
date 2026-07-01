# Shopify Catalog Test Automation

Python Playwright + pytest automation test suite for Shopify Sauce Demo catalog.

## Installation

```bash
pip install pytest pytest-playwright
playwright install chromium
```

## Required Environment Variables

The test suite reads the following environment variables:

- `BASE_URL` — Shopify application base URL (default: `https://sauce-demo.myshopify.com`)

### Example .env file

```bash
BASE_URL=https://sauce-demo.myshopify.com
```

## Running Tests

```bash
# Run all tests
pytest

# Run with headed browser (for debugging)
pytest --headed --slowmo=200

# Run specific test file
pytest tests/test_shopify_catalog.py

# Run with verbose output
pytest -v
```

## Project Structure

```
.
├── conftest.py                       # Playwright fixtures and shared setup
├── pytest.ini                        # pytest configuration
├── pages/
│   └── catalog_page.py              # CatalogPage object class
├── tests/
│   └── test_shopify_catalog.py      # Catalog display tests
├── screenshots/                      # Test execution screenshots
└── page_locators/                    # Captured DOM selectors per step
```

## Test Coverage

- **test_shopify_catalog_product_display**: Verifies product catalog page loads correctly, all products are visible, and validates price display and layout alignment for Grey Jacket, Noir Jacket, and Striped Top products.

## Notes

- Tests run headless by default in CI/CD environments
- Screenshots are captured after each test step for debugging
- All selectors were captured from live browser interaction with the actual application
