# Playwright Test Automation - Sauce Demo

This repository contains Python Playwright + pytest automation tests for the Sauce Demo Shopify site.

## Project Structure

```
repo_66f9ccb8fd274855b70c3c1ffab078ea/
├── conftest.py                 # Playwright fixtures and shared setup
├── pytest.ini                  # pytest configuration
├── pages/                      # Page Object Model classes
│   ├── home_page.py           # HomePage - main landing page
│   └── catalog_page.py        # CatalogPage - products catalog page
├── tests/                      # Test files
│   └── test_catalog_navigation.py  # Catalog navigation performance test
├── screenshots/                # Test execution screenshots
└── page_locators/             # Step-wise locator documentation (JSON)
```

## Required Environment Variables

All tests read configuration from environment variables. The following variables must be set before running tests:

| Variable | Description | Example |
|----------|-------------|---------|
| `BASE_URL` | Application base URL for the Sauce Demo site | `https://sauce-demo.myshopify.com/` |

### Setting Environment Variables

**Windows (PowerShell):**
```powershell
$env:BASE_URL="https://sauce-demo.myshopify.com/"
```

**Windows (Command Prompt):**
```cmd
set BASE_URL=https://sauce-demo.myshopify.com/
```

**Linux/macOS (bash/zsh):**
```bash
export BASE_URL="https://sauce-demo.myshopify.com/"
```

### Using a .env file

Alternatively, create a `.env` file in the repository root:

```env
BASE_URL=https://sauce-demo.myshopify.com/
```

Then load it before running tests (requires python-dotenv):
```bash
pip install python-dotenv
python -c "from dotenv import load_dotenv; load_dotenv()"
pytest
```

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

2. Install dependencies:
```bash
pip install pytest playwright pytest-playwright
python -m playwright install chromium
```

## Running Tests

**Run all tests:**
```bash
pytest
```

**Run with headed browser (visible):**
```bash
pytest --headed --slowmo=200
```

**Run specific test file:**
```bash
pytest tests/test_catalog_navigation.py
```

**Run with verbose output:**
```bash
pytest -v --tb=long
```

**Run with HTML report:**
```bash
pytest --html=report.html --self-contained-html
```

## Test Features

- **Page Object Model (POM)** pattern for maintainability
- **Automatic screenshots** at each test step
- **Performance measurement** for navigation timing
- **Strict element validation** with Playwright's built-in auto-waiting
- **No hardcoded credentials** — all config from environment variables

## Test Cases

### test_catalog_navigation_performance
**Purpose:** Validates that clicking the Catalog navigation link loads the catalog page within 2 seconds.

**Steps:**
1. Navigate to homepage
2. Locate Catalog link
3. Click Catalog link (start timer)
4. Wait for page load
5. Validate products are displayed (stop timer)
6. Assert navigation time < 2 seconds

## CI/CD Integration

This test suite is designed for CI/CD pipeline integration:

- Runs headless by default (no `--headed` flag needed)
- Fails loudly if environment variables are missing (no defaults)
- Generates screenshots on failure (`--tracing retain-on-failure`)
- Exit code 0 on success, non-zero on failure

**Example GitLab CI:**
```yaml
test:
  script:
    - pip install -r requirements.txt
    - python -m playwright install chromium
    - export BASE_URL="https://sauce-demo.myshopify.com/"
    - pytest --html=report.html
  artifacts:
    when: always
    paths:
      - report.html
      - screenshots/
```

## Troubleshooting

**Error: `KeyError: 'BASE_URL'`**
- Ensure the `BASE_URL` environment variable is set before running tests

**Error: `playwright._impl._api_types.Error: Browser executable not found`**
- Run `python -m playwright install chromium` to install browser binaries

**Tests timing out:**
- Check network connectivity to the application URL
- Verify the BASE_URL is correct and accessible

## License

MIT License
