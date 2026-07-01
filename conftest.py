import os
import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Configure browser context with HTTPS error handling."""
    return {**browser_context_args, "ignore_https_errors": True}


@pytest.fixture(scope="session")
def base_url() -> str:
    """
    Application base URL (from env: BASE_URL).

    Raises:
        KeyError: If BASE_URL environment variable is not set.
    """
    return os.environ["BASE_URL"]
