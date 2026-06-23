import time
from playwright.sync_api import Page
from pages.home_page import HomePage
from pages.catalog_page import CatalogPage


def test_catalog_navigation_performance(page: Page, base_url: str):
    """
    Test Case: shopify_tc001_2306
    Verify that clicking the Catalog link navigates to the Catalog page and measure navigation time.

    Steps:
    1. Navigate to the homepage at https://sauce-demo.myshopify.com/
    2. Locate the 'Catalog' navigation link in the header menu
    3. Click on the 'Catalog' navigation link
    4. Start timer to measure navigation time
    5. Wait for the Catalog page to load completely
    6. Stop timer and record navigation time
    """
    # Step 1: Navigate to the homepage
    home_page = HomePage(page)
    home_page.navigate(base_url)

    # Step 2 & 3: Locate and click the Catalog navigation link
    # Start timer before clicking
    start_time = time.time()
    home_page.click_catalog_link()

    # Step 4 & 5: Wait for the Catalog page to load completely
    catalog_page = CatalogPage(page)
    catalog_page.wait_for_page_load()

    # Step 6: Stop timer and record navigation time
    end_time = time.time()
    navigation_time = end_time - start_time

    # Verify the Catalog page has loaded successfully
    catalog_page.verify_page_loaded()

    # Log the navigation time
    print(f"\n✓ Catalog page loaded successfully")
    print(f"✓ Navigation time: {navigation_time:.3f} seconds")

    # Optional: Assert that navigation time is within acceptable limits (e.g., < 5 seconds)
    assert navigation_time < 5.0, f"Navigation took too long: {navigation_time:.3f}s"
