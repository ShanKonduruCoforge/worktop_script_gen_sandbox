import os
import time
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.catalog_page import CatalogPage


def test_catalog_navigation_performance(page: Page, base_url: str) -> None:
    """
    Test Case: Catalog Navigation Performance Test

    Steps:
        Step 1: Navigate to the homepage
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
    home_page = HomePage(page)
    catalog_page = CatalogPage(page)

    # Step 1: Navigate to the homepage
    home_page.navigate(base_url)
    page.screenshot(path="screenshots/step_001_navigate.png")
    expect(page).to_have_url(base_url)
    expect(home_page.header_menu).to_be_visible()

    # Step 2: Locate the 'Catalog' navigation link in the header menu
    page.screenshot(path="screenshots/step_002_locate_catalog.png")
    expect(home_page.catalog_link).to_be_visible()
    expect(home_page.catalog_link).to_be_enabled()

    # Step 3: Click on the 'Catalog' navigation link
    # Step 4: Start timer to measure navigation time
    start_time = time.perf_counter()
    home_page.click_catalog_link()
    page.screenshot(path="screenshots/step_003_click_catalog.png")
    expect(page).to_have_url("**/collections/all")

    # Step 5: Wait for the Catalog page to load completely
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshots/step_005_page_loaded.png")
    expect(catalog_page.products_heading).to_be_visible()
    expect(catalog_page.product_items.first).to_be_visible()

    # Step 6: Stop timer and record navigation time
    end_time = time.perf_counter()
    navigation_time = end_time - start_time
    page.screenshot(path="screenshots/step_006_timer_stop.png")

    # Validate navigation completed within 2 seconds
    assert navigation_time < 2.0, f"Navigation took {navigation_time:.2f}s, expected < 2.0s"

    # Additional validation: verify products are displayed
    product_count = catalog_page.get_product_count()
    assert product_count > 0, f"Expected products to be displayed, found {product_count}"
