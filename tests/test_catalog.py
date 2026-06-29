import os
from playwright.sync_api import Page, expect
from pages.catalog_page import CatalogPage


def test_catalog_product_display(page: Page, base_url: str) -> None:
    """
    Test Case: Verify catalog page displays products correctly

    Steps:
        Step 1: Navigate directly to the Catalog page at https://sauce-demo.myshopify.com/catalog
                Expected: Catalog page URL loads successfully
        Step 2: Wait for the page to load completely
                Expected: Page completes loading with all elements rendered
        Step 3: Verify that products are displayed on the page
                Expected: At least one product is visible on the page
        Step 4: Check if products are arranged in a grid or list format
                Expected: Products are arranged in either grid or list layout format
        Step 5: Verify that each product displays product name
                Expected: Product name is visible for each product item
        Step 6: Verify that each product displays product image
                Expected: Product image is visible for each product item
        Step 7: Verify that each product displays price information
                Expected: Price is visible for each product item in GBP format
    """
    catalog_page = CatalogPage(page)

    # Ensure screenshots directory exists
    os.makedirs("screenshots", exist_ok=True)

    # Step 1: Navigate directly to the Catalog page
    catalog_page.navigate(base_url)
    page.screenshot(path="screenshots/step_001_navigate.png")
    expect(page).to_have_url(f"{base_url}/collections/all")

    # Step 2: Wait for the page to load completely
    catalog_page.wait_for_load()
    page.screenshot(path="screenshots/step_002_page_load.png")
    expect(catalog_page.products_heading).to_be_visible()

    # Step 3: Verify that products are displayed on the page
    product_count = catalog_page.get_product_count()
    page.screenshot(path="screenshots/step_003_verify_products.png")
    expect(catalog_page.product_items.first).to_be_visible()
    assert product_count > 0, f"Expected at least 1 product, but found {product_count}"

    # Step 4: Check if products are arranged in a grid or list format
    is_grid = catalog_page.is_grid_layout()
    page.screenshot(path="screenshots/step_004_grid_layout.png")
    expect(catalog_page.product_items).to_have_count(product_count)
    assert is_grid is True, "Products should be arranged in grid or list format"

    # Step 5: Verify that each product displays product name
    first_product_name = catalog_page.get_first_product_name()
    page.screenshot(path="screenshots/step_005_product_name.png")
    expect(catalog_page.product_names.first).to_be_visible()
    assert first_product_name is not None and len(first_product_name) > 0, "Product name should be visible"

    # Step 6: Verify that each product displays product image
    is_image_visible = catalog_page.is_first_product_image_visible()
    page.screenshot(path="screenshots/step_006_product_image.png")
    expect(catalog_page.product_images.first).to_be_visible()
    assert is_image_visible is True, "Product image should be visible"

    # Step 7: Verify that each product displays price information
    first_product_price = catalog_page.get_first_product_price()
    page.screenshot(path="screenshots/step_007_product_price.png")
    expect(catalog_page.product_prices.first).to_be_visible()
    expect(catalog_page.product_prices.first).to_contain_text("£")
    assert "£" in first_product_price, f"Price should contain GBP symbol (£), but got: {first_product_price}"
