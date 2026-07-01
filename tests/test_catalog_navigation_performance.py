import os
import time
from playwright.sync_api import Page, expect
from pages.homepage import HomePage
from pages.catalog_page import CatalogPage


def test_catalog_navigation_performance(page: Page, base_url: str) -> None:
    """
    Test Case: Catalog Navigation Performance Test

    Steps:
        Step 1: Navigate to the homepage (from env: BASE_URL)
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
    homepage = HomePage(page)
    catalog_page = CatalogPage(page)

    # Step 1: Navigate to the homepage (from env: BASE_URL)
    homepage.navigate(base_url)
    page.screenshot(path="screenshots/step_001_navigate_homepage.png")
    expect(homepage.header_logo).to_be_visible()

    # Step 2: Locate the 'Catalog' navigation link in the header menu
    page.screenshot(path="screenshots/step_002_locate_catalog_link.png")
    expect(homepage.catalog_nav_link).to_be_visible()

    # Step 3: Click on the 'Catalog' navigation link
    # Step 4: Start timer to measure navigation time
    start_time = time.time()
    homepage.click_catalog_link()
    page.screenshot(path="screenshots/step_003_click_catalog_link.png")
    expect(page).to_have_url("**/collections/all")

    # Step 4 screenshot (timer conceptual step)
    page.screenshot(path="screenshots/step_004_start_timer.png")
    assert start_time > 0, "Timer should have started"

    # Step 5: Wait for the Catalog page to load completely
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshots/step_005_catalog_page_loaded.png")
    expect(catalog_page.page_heading).to_be_visible()
    expect(catalog_page.product_listings.first).to_be_visible()

    # Step 6: Stop timer and record navigation time
    end_time = time.time()
    navigation_time = end_time - start_time
    page.screenshot(path="screenshots/step_006_stop_timer.png")
    assert navigation_time < 2.0, f"Navigation took {navigation_time:.2f}s, expected < 2.0s"

    # Log the actual navigation time for CI/CD reporting
    print(f"\nCatalog navigation completed in {navigation_time:.3f} seconds")
