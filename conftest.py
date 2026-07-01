import os
import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "ignore_https_errors": True}


@pytest.fixture(scope="session")
def base_url() -> str:
    """
    Application base URL loaded from environment variable.
    Raises KeyError if BASE_URL is not set.
    """
    return os.environ["BASE_URL"]
