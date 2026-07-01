import os
import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "ignore_https_errors": True}


@pytest.fixture(scope="session")
def base_url() -> str:
    """
    Retrieve the application base URL from environment variables.

    Returns:
        str: Base URL for the application (from env: BASE_URL)
    """
    return os.environ["BASE_URL"]
