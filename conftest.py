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
    Return the application base URL.

    Reads from env: BASE_URL
    Falls back to localhost if not set (non-secret default allowed).
    """
    return os.environ.get("BASE_URL", "http://localhost:3000")
