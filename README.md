# worktop_script_gen_sandbox

Automated test suite for Sauce Demo Shopify site using Python Playwright + pytest.

## Project Structure

```
repo_ae8e275c006c499885da5a9a5d6ebe74/
├── conftest.py                           # Playwright fixtures and shared setup
├── pytest.ini                            # pytest + playwright configuration
├── pages/                                # Page Object Model classes
│   ├── home_page.py                     # Homepage interactions
│   └── catalog_page.py                  # Catalog/Products page interactions
├── tests/                                # Test cases
│   └── test_catalog_navigation_performance.py
├── screenshots/                          # Test execution screenshots
└── page_locators/                       # JSON files with selector metadata
```

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install pytest playwright pytest-playwright

# Install Playwright browsers
playwright install chromium
```

## Required Environment Variables

The test suite reads configuration from environment variables. Set these before running tests:

| Variable   | Description                                      | Example                              |
|------------|--------------------------------------------------|--------------------------------------|
| `BASE_URL` | Application base URL (optional, has default)     | `https://sauce-demo.myshopify.com/`  |

### Setting Environment Variables

**Windows (PowerShell):**
```powershell
$env:BASE_URL="https://sauce-demo.myshopify.com/"
```

**Windows (Command Prompt):**
```cmd
set BASE_URL=https://sauce-demo.myshopify.com/
```

**Linux/Mac:**
```bash
export BASE_URL="https://sauce-demo.myshopify.com/"
```

### Using a .env file (optional)

Create a `.env` file in the project root:

```env
BASE_URL=https://sauce-demo.myshopify.com/
```

Note: You'll need to install `python-dotenv` and load it in `conftest.py` to use `.env` files.

## Running Tests

```bash
# Run all tests
pytest

# Run with visible browser
pytest --headed

# Run with slow motion (helps debugging)
pytest --headed --slowmo=500

# Run specific test
pytest tests/test_catalog_navigation_performance.py

# Run with verbose output
pytest -v

# Run with live logging
pytest -v -s
```

## Test Output

- **Screenshots**: Captured in `screenshots/` directory for each test step
- **Traces**: Retained on failure (configured in `pytest.ini`)
- **Test Reports**: Console output with pass/fail status and performance metrics

## Test Coverage

### test_catalog_navigation_performance.py
Tests the performance of navigating from homepage to catalog page:
- Measures navigation time from click to full page load
- Verifies page loads within 2 seconds
- Validates all UI elements load correctly

## CI/CD Integration

Run tests in CI pipelines:

```bash
# Headless mode (default)
pytest --browser chromium --tracing retain-on-failure

# Generate JUnit XML report
pytest --junitxml=test-results.xml

# Generate HTML report (requires pytest-html)
pytest --html=report.html --self-contained-html
```

## Troubleshooting

**Issue**: `playwright command not found`
**Solution**: Run `playwright install` after installing pytest-playwright

**Issue**: Tests fail with timeout errors
**Solution**: Check network connectivity and BASE_URL accessibility

**Issue**: Screenshots not saved
**Solution**: Ensure `screenshots/` directory exists and has write permissions

## Contributing

When adding new tests:
1. Create page objects in `pages/` following the existing pattern
2. Name locators by UI purpose, not DOM attributes
3. Add one assertion per test step
4. Capture screenshots after each action
5. Document expected results in test docstrings

## License

See LICENSE file for details.
