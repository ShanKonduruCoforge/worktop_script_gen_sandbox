import time
import pytest
from playwright.sync_api import Page, expect
from pages.homepage_page import HomePage
from pages.catalog_page import CatalogPage


def test_catalog_navigation_performance(page: Page, base_url: str) -> None:
    """
    Test Case: Catalog Navigation Performance Test

    Steps:
        Step 1: Navigate to the homepage at https://sauce-demo.myshopify.com/
                Expected: Homepage loads successfully with header menu visible
        Step 2: Locate the 'Catalog' navigation link in the header menu
                Expected: 'Catalog' link is visible and clickable in the header menu
        Step 3: Click on the 'Catalog' navigation link
                Expected: Click action is registered and navigation begins
        Step 4: Start timer to measure navigation time
                Expected: Timer starts recording
        Step 5: Wait for the Catalog page to load completely
                Expected: Catalog page loads and displays product listings
        Step 6: Stop timer and record navigation time
                Expected: Navigation completes within 2 seconds from click to full page load
    """
    # Initialize page objects
    homepage = HomePage(page)
    catalog_page = CatalogPage(page)

    # Step 1: Navigate to the homepage at https://sauce-demo.myshopify.com/
    homepage.navigate(base_url)
    page.screenshot(path="screenshots/step_001_navigate.png")
    expect(page).to_have_url(base_url + "/")
    expect(homepage.catalog_link).to_be_visible()

    # Step 2: Locate the 'Catalog' navigation link in the header menu
    catalog_link_visible = homepage.is_catalog_link_visible()
    page.screenshot(path="screenshots/step_002_locate_catalog.png")
    expect(homepage.catalog_link).to_be_visible()
    assert catalog_link_visible is True, "Catalog link should be visible in header menu"

    # Step 3: Click on the 'Catalog' navigation link
    # Step 4: Start timer to measure navigation time
    start_time = time.perf_counter()
    homepage.click_catalog()
    page.screenshot(path="screenshots/step_003_click_catalog.png")
    expect(page).to_have_url("**/collections/all")

    # Step 5: Wait for the Catalog page to load completely
    catalog_page.wait_for_page_load()
    page.screenshot(path="screenshots/step_005_catalog_loaded.png")
    expect(catalog_page.products_heading).to_be_visible()
    expect(page).to_have_title("Products – Sauce Demo")

    # Step 6: Stop timer and record navigation time
    end_time = time.perf_counter()
    navigation_time = end_time - start_time
    page.screenshot(path="screenshots/step_006_timer_complete.png")
    expect(catalog_page.products_heading).to_have_text("Products")

    # Validate navigation time is within 2 seconds
    assert navigation_time < 2.0, f"Navigation took {navigation_time:.2f}s, expected < 2.0s"
    print(f"\nNavigation Performance: {navigation_time:.3f} seconds")
