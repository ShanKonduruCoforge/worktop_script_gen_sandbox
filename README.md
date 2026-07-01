# Sauce Demo Playwright Test Suite

This repository contains Python Playwright + pytest automation tests for the Sauce Demo application.

## Project Structure

```
.
├── conftest.py                 # Playwright fixtures and shared setup
├── pytest.ini                  # pytest configuration
├── pages/                      # Page Object Model classes
│   ├── homepage.py            # Homepage page object
│   └── catalog_page.py        # Catalog page object
├── tests/                      # Test files
│   └── test_catalog_navigation_performance.py
├── page_locators/              # Selector documentation (JSON)
└── screenshots/                # Test execution screenshots
```

## Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Install dependencies:

```bash
pip install playwright pytest pytest-playwright
```

2. Install Playwright browsers:

```bash
playwright install chromium
```

## Required Environment Variables

All tests require the following environment variables to be set before execution:

| Variable | Description | Required |
|----------|-------------|----------|
| `BASE_URL` | Application base URL for the Sauce Demo site | Yes |

### Setting Environment Variables

#### Linux/macOS (bash/zsh)

```bash
export BASE_URL=https://your-application-url.com/
```

Or create a `.env` file in the project root:

```env
BASE_URL=https://your-application-url.com/
```

Then load it before running tests:

```bash
set -a
source .env
set +a
pytest
```

#### Windows (PowerShell)

```powershell
$env:BASE_URL="https://your-application-url.com/"
pytest
```

#### Windows (Command Prompt)

```cmd
set BASE_URL=https://your-application-url.com/
pytest
```

## Running Tests

### Run all tests

```bash
pytest
```

### Run a specific test file

```bash
pytest tests/test_catalog_navigation_performance.py
```

### Run with verbose output

```bash
pytest -v
```

### Run in headed mode (visible browser)

```bash
pytest --headed --slowmo=200
```

### Run with specific browser

```bash
pytest --browser chromium
pytest --browser firefox
pytest --browser webkit
```

### Run with screenshots and traces (for debugging)

```bash
pytest --screenshot on --tracing on
```

## Test Reports

- Test execution screenshots are saved to `screenshots/`
- Playwright traces (on failure) are saved to `test-results/`

## CI/CD Integration

### GitHub Actions Example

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
      - uses: actions/upload-artifact@v3
        if: always()
        with:
          name: test-results
          path: |
            screenshots/
            test-results/
```

## Contributing

When adding new tests:

1. Follow the Page Object Model pattern
2. Add page objects to `pages/` directory
3. Add test files to `tests/` directory with `test_` prefix
4. Document selectors in `page_locators/` as JSON files
5. Update this README with any new environment variables

## License

See LICENSE file for details.
