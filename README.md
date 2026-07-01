# Shopify Catalog Test Automation

This repository contains Python Playwright + pytest automation tests for the Shopify catalog product display functionality.

## Project Structure

```
.
├── conftest.py                      # Playwright fixtures and shared setup
├── pytest.ini                       # pytest configuration
├── pages/
│   └── catalog_page.py             # Catalog page object class
├── tests/
│   └── test_catalog_product_display.py  # Product display verification test
├── page_locators/                  # JSON files documenting each step's selector
│   └── step_*.json                 # Step-by-step selector documentation
└── screenshots/                    # Test execution screenshots
    └── step_*.png                  # Screenshots captured during test execution
```

## Required Environment Variables

Before running the tests, you must set the following environment variables:

| Variable | Description | Example |
|----------|-------------|---------|
| `BASE_URL` | Application base URL | `https://your-application-url.com/` |

### Setting Environment Variables

#### Windows (PowerShell)
```powershell
$env:BASE_URL="https://your-application-url.com/"
```

#### Windows (Command Prompt)
```cmd
set BASE_URL=https://your-application-url.com/
```

#### Linux/macOS (Bash/Zsh)
```bash
export BASE_URL="https://your-application-url.com/"
```

#### Using a .env file (recommended for development)

Create a `.env` file in the repository root:

```env
BASE_URL=https://your-application-url.com/
```

**Note:** Never commit the `.env` file to version control. It is already included in `.gitignore`.

## Installation

1. **Install Python 3.8 or higher**

2. **Install dependencies:**

```bash
pip install playwright pytest pytest-playwright
```

3. **Install Playwright browsers:**

```bash
playwright install chromium
```

## Running Tests

### Run all tests (headless mode)

```bash
pytest
```

### Run with browser visible (headed mode)

```bash
pytest --headed
```

### Run with slow motion for debugging

```bash
pytest --headed --slowmo=200
```

### Run a specific test file

```bash
pytest tests/test_catalog_product_display.py
```

### Run with verbose output

```bash
pytest -v
```

### Run with detailed trace on failure

```bash
pytest --tracing on
```

## Test Coverage

- **test_catalog_product_display.py**: Verifies product display on the catalog page including:
  - Catalog page navigation
  - Product listings loaded successfully
  - Product visibility (Grey Jacket, Noir Jacket, Striped Top)
  - Price display verification
  - Text alignment verification (product names and prices)
  - Image centering verification

## Screenshots

During test execution, screenshots are automatically captured at each step and saved to the `screenshots/` directory. These screenshots are useful for:

- Debugging test failures
- Visual verification of test execution
- Documentation and reporting

## Page Locator Documentation

The `page_locators/` directory contains JSON files documenting each test step's selector information:

- Selector used (CSS, XPath, text, role)
- Whether the element was found
- Validation notes
- Associated screenshot file

This documentation aids in test maintenance and troubleshooting selector issues.

## CI/CD Integration

The tests are designed to run in CI/CD pipelines. Key considerations:

- Tests run in headless mode by default (`pytest.ini` does not include `--headed`)
- Tracing is retained on failure for debugging
- Screenshots are captured at each step
- No interactive prompts or user input required

### Example GitHub Actions workflow

```yaml
name: Playwright Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          pip install playwright pytest pytest-playwright
          playwright install chromium --with-deps
      - name: Run tests
        env:
          BASE_URL: ${{ secrets.BASE_URL }}
        run: pytest
      - name: Upload screenshots on failure
        if: failure()
        uses: actions/upload-artifact@v3
        with:
          name: screenshots
          path: screenshots/
```

## Troubleshooting

### Environment variable not set

If you see an error like `KeyError: 'BASE_URL'`, ensure you have set the required environment variable before running the tests.

### Browser not installed

If you see an error about missing browsers, run:

```bash
playwright install chromium
```

### Element not found

Check the `page_locators/*.json` files for the failing step to see the selector being used and validation notes.

## Contributing

When adding new tests:

1. Create page object classes in `pages/` for new pages
2. Define all locators as class attributes in `__init__`
3. Name locator attributes after the element's UI purpose (not DOM attributes)
4. Add test functions to `tests/` directory
5. Include screenshots and assertions for every test step
6. Document selectors in `page_locators/` directory

## License

See LICENSE file for details.
