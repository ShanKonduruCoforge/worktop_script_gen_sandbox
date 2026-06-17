"""
Pytest configuration and fixtures for API automation tests.
Provides shared setup for Playwright APIRequestContext, base URL, and authentication.
"""
import os
import pytest
from typing import Generator
from playwright.sync_api import Playwright, APIRequestContext


@pytest.fixture(scope="session")
def base_url() -> str:
    """
    Base URL for the pet store API.
    Can be overridden via BASE_URL environment variable.
    """
    return os.environ.get("BASE_URL", "https://petstore.swagger.io/v2")


@pytest.fixture(scope="session")
def api_token() -> str:
    """
    API authentication token.
    Reads from API_TOKEN environment variable.
    Returns empty string if not set (for endpoints that don't require auth).
    """
    return os.environ.get("API_TOKEN", "")


@pytest.fixture(scope="session")
def auth_headers(api_token: str) -> dict:
    """
    Authentication headers for API requests.
    Uses Bearer token if API_TOKEN is set.
    """
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    if api_token:
        headers["Authorization"] = f"Bearer {api_token}"
    return headers


@pytest.fixture(scope="session")
def playwright_context(playwright: Playwright) -> Generator[Playwright, None, None]:
    """
    Playwright instance for the test session.
    """
    yield playwright


@pytest.fixture(scope="session")
def api_request_context(
    playwright_context: Playwright,
    base_url: str,
    auth_headers: dict
) -> Generator[APIRequestContext, None, None]:
    """
    Playwright APIRequestContext for making HTTP requests.
    Configured with base URL and authentication headers.
    """
    request_context = playwright_context.request.new_context(
        base_url=base_url,
        extra_http_headers=auth_headers
    )
    yield request_context
    request_context.dispose()
