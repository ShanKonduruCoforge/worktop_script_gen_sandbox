# Playwright Test Automation - Sauce Demo

This repository contains Python Playwright + pytest automation tests for the Sauce Demo Shopify site.

## Project Structure

```
repo_ded2cad4491c4777a762105e38d50f88/
├── conftest.py                   # Playwright fixtures and shared setup
├── pytest.ini                    # pytest + playwright configuration
├── pages/                        # Page Object Model classes
│   ├── home_page.py             # HomePage class
│   └── catalog_page.py          # CatalogPage class
├── tests/                        # Test files
│   └── test_catalog_navigation.py
├── screenshots/                  # Test execution screenshots
├── page_locators/               # Selector documentation (JSON)
└── README.md                    # This file
```

## Prerequisites

- Python 3.8 or higher
- pip package manager

## Installation

1. Clone this repository
2. Install dependencies:

```bash
pip install pytest playwright pytest-playwright
python -m playwright install chromium
```

## Required Environment Variables

Before running the tests, you must set the following environment variables:

| Variable   | Description                                    | Example                               |
|------------|------------------------------------------------|---------------------------------------|
| `BASE_URL` | Application base URL for the Sauce Demo site  | `https://sauce-demo.myshopify.com/`   |

### Setting Environment Variables

**Windows (Command Prompt):**
```cmd
set BASE_URL=https://sauce-demo.myshopify.com/
```

**Windows (PowerShell):**
```powershell
$env:BASE_URL="https://sauce-demo.myshopify.com/"
```

**Linux/macOS:**
```bash
export BASE_URL="https://sauce-demo.myshopify.com/"
```

### Using a .env file

Create a `.env` file in the repository root:

```env
BASE_URL=https://sauce-demo.myshopify.com/
```

Then load it before running tests (requires `python-dotenv`):

```bash
pip install python-dotenv
```

```python
# In your test runner or shell script
from dotenv import load_dotenv
load_dotenv()
```

## Running Tests

### Run all tests (headless):
```bash
pytest
```

### Run with browser visible (headed mode):
```bash
pytest --headed
```

### Run with slow motion (for debugging):
```bash
pytest --headed --slowmo=200
```

### Run a specific test file:
```bash
pytest tests/test_catalog_navigation.py
```

### Run with verbose output:
```bash
pytest -v
```

### Generate HTML report:
```bash
pytest --html=report.html --self-contained-html
```

## Test Reports

- Test traces are retained on failure (configured in `pytest.ini`)
- Screenshots are saved to the `screenshots/` directory during test execution
- Playwright traces can be viewed with: `playwright show-trace <trace-file>`

## Page Object Model

This project follows the Page Object Model (POM) pattern:

- **Page Objects** (`pages/`): Contain locators and methods for interacting with web elements
- **Tests** (`tests/`): Contain test logic and assertions using page objects
- **Fixtures** (`conftest.py`): Shared setup and teardown logic

## Continuous Integration

To run tests in CI/CD pipelines:

1. Ensure environment variables are set in your CI configuration
2. Install dependencies in the CI environment
3. Run tests with: `pytest --browser chromium --tracing retain-on-failure`

## Troubleshooting

### Missing environment variables
If you see `KeyError: 'BASE_URL'`, ensure the environment variable is set before running tests.

### Browser not found
Run `python -m playwright install chromium` to install the Chromium browser.

### Tests timing out
Increase the default timeout in `conftest.py` or use `--timeout` flag with pytest.

## License

See LICENSE file for details.
