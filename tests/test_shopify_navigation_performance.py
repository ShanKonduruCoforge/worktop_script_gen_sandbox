import time
import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.catalog_page import CatalogPage


def test_catalog_navigation_performance(page: Page, base_url: str) -> None:
    """
    Test Case: Shopify TC001 - Catalog Navigation Performance

    Verifies that navigation from homepage to Catalog page completes
    within 2 seconds with all expected elements loaded.
    """
    home_page = HomePage(page)
    catalog_page = CatalogPage(page)

    # Step 1: Navigate to the homepage at https://sauce-demo.myshopify.com/
    home_page.navigate(base_url)
    page.screenshot(path="screenshots/step_001_navigate_homepage.png")
    expect(page).to_have_url(base_url + "/")

    # Step 2: Locate the 'Catalog' navigation link in the header menu
    catalog_link = home_page.get_catalog_link()
    page.screenshot(path="screenshots/step_002_locate_catalog_link.png")
    expect(catalog_link).to_be_visible()

    # Step 3: Click on the 'Catalog' navigation link
    home_page.click_catalog()
    page.screenshot(path="screenshots/step_003_click_catalog.png")
    expect(page).to_have_url(base_url + "/collections/all")

    # Step 4: Start timer to measure navigation time
    start_time = time.time()
    page.screenshot(path="screenshots/step_004_timer_start.png")

    # Step 5: Wait for the Catalog page to load completely
    catalog_page.wait_for_page_load()
    page.screenshot(path="screenshots/step_005_catalog_loaded.png")
    expect(catalog_page.get_products_heading()).to_be_visible()

    # Step 6: Stop timer and record navigation time
    end_time = time.time()
    navigation_time = end_time - start_time
    page.screenshot(path="screenshots/step_006_timer_stop.png")

    # Assert navigation completes within 2 seconds
    assert navigation_time <= 2.0, f"Navigation took {navigation_time:.2f}s, expected <= 2.0s"

    # Additional verification: Ensure product listings are visible
    expect(catalog_page.get_products_heading()).to_have_text("Products")

    print(f"✓ Catalog navigation completed in {navigation_time:.2f} seconds")
