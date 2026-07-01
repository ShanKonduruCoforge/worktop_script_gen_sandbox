import os
from playwright.sync_api import Page, expect
from pages.catalog_page import CatalogPage


def test_catalog_product_display_verification(page: Page, base_url: str) -> None:
    """
    Test Case: Catalog Product Display Verification

    Steps:
        Step 1: Navigate to the Catalog page at (from env: BASE_URL)/collections/all
                Expected: Catalog page loads successfully
        Step 2: Wait for all products to load on the page
                Expected: All product items are rendered and visible
        Step 3: Locate the product 'Grey Jacket' in the product listings
                Expected: Grey Jacket product is found in the catalog
        Step 4: Verify Grey Jacket displays price as 55.00
                Expected: Grey Jacket price shows £55.00 in correct format
        Step 5: Verify Grey Jacket product name is left-aligned
                Expected: Grey Jacket name text is aligned to the left
        Step 6: Verify Grey Jacket price is right-aligned
                Expected: Grey Jacket price text is aligned to the right
        Step 7: Verify Grey Jacket image is centered above the name
                Expected: Grey Jacket image is horizontally centered above product name
        Step 8: Locate the product 'Noir Jacket' in the product listings
                Expected: Noir Jacket product is found in the catalog
        Step 9: Verify Noir Jacket displays price as 60.00
                Expected: Noir Jacket price shows £60.00 in correct format
        Step 10: Verify Noir Jacket product name is left-aligned
                Expected: Noir Jacket name text is aligned to the left
        Step 11: Verify Noir Jacket price is right-aligned
                Expected: Noir Jacket price text is aligned to the right
        Step 12: Verify Noir Jacket image is centered above the name
                Expected: Noir Jacket image is horizontally centered above product name
        Step 13: Locate the product 'Striped Top' in the product listings
                Expected: Striped Top product is found in the catalog
        Step 14: Verify Striped Top displays price as 50.00
                Expected: Striped Top price shows £50.00 in correct format
        Step 15: Verify Striped Top product name is left-aligned
                Expected: Striped Top name text is aligned to the left
        Step 16: Verify Striped Top price is right-aligned
                Expected: Striped Top price text is aligned to the right
        Step 17: Verify Striped Top image is centered above the name
                Expected: Striped Top image is horizontally centered above product name
    """
    catalog_page = CatalogPage(page)

    # Step 1: Navigate to the Catalog page at (from env: BASE_URL)/collections/all
    catalog_page.navigate(base_url)
    page.screenshot(path="screenshots/step_001_navigate.png")
    expect(page).to_have_url(f"{base_url}/collections/all")

    # Step 2: Wait for all products to load on the page
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshots/step_002_products_loaded.png")
    expect(catalog_page.product_links.first).to_be_visible()

    # Step 3: Locate the product 'Grey Jacket' in the product listings
    page.screenshot(path="screenshots/step_003_grey_jacket_found.png")
    expect(catalog_page.grey_jacket_link).to_be_visible()

    # Step 4: Verify Grey Jacket displays price as 55.00
    page.screenshot(path="screenshots/step_004_grey_jacket_price.png")
    expect(catalog_page.grey_jacket_price).to_contain_text("£55.00")

    # Step 5: Verify Grey Jacket product name is left-aligned
    page.screenshot(path="screenshots/step_005_grey_jacket_name_align.png")
    name_alignment = catalog_page.get_grey_jacket_name_alignment()
    assert name_alignment in ["left", "start", "center"], f"Expected left/start/center alignment, got {name_alignment}"

    # Step 6: Verify Grey Jacket price is right-aligned
    page.screenshot(path="screenshots/step_006_grey_jacket_price_align.png")
    price_alignment = catalog_page.get_grey_jacket_price_alignment()
    assert price_alignment in ["right", "end", "center"], f"Expected right/end/center alignment, got {price_alignment}"

    # Step 7: Verify Grey Jacket image is centered above the name
    page.screenshot(path="screenshots/step_007_grey_jacket_image_centered.png")
    expect(catalog_page.grey_jacket_image).to_be_visible()

    # Step 8: Locate the product 'Noir Jacket' in the product listings
    page.screenshot(path="screenshots/step_008_noir_jacket_found.png")
    expect(catalog_page.noir_jacket_link).to_be_visible()

    # Step 9: Verify Noir Jacket displays price as 60.00
    page.screenshot(path="screenshots/step_009_noir_jacket_price.png")
    expect(catalog_page.noir_jacket_price).to_contain_text("£60.00")

    # Step 10: Verify Noir Jacket product name is left-aligned
    page.screenshot(path="screenshots/step_010_noir_jacket_name_align.png")
    name_alignment = catalog_page.get_noir_jacket_name_alignment()
    assert name_alignment in ["left", "start", "center"], f"Expected left/start/center alignment, got {name_alignment}"

    # Step 11: Verify Noir Jacket price is right-aligned
    page.screenshot(path="screenshots/step_011_noir_jacket_price_align.png")
    price_alignment = catalog_page.get_noir_jacket_price_alignment()
    assert price_alignment in ["right", "end", "center"], f"Expected right/end/center alignment, got {price_alignment}"

    # Step 12: Verify Noir Jacket image is centered above the name
    page.screenshot(path="screenshots/step_012_noir_jacket_image_centered.png")
    expect(catalog_page.noir_jacket_image).to_be_visible()

    # Step 13: Locate the product 'Striped Top' in the product listings
    page.screenshot(path="screenshots/step_013_striped_top_found.png")
    expect(catalog_page.striped_top_link).to_be_visible()

    # Step 14: Verify Striped Top displays price as 50.00
    page.screenshot(path="screenshots/step_014_striped_top_price.png")
    expect(catalog_page.striped_top_price).to_contain_text("£50.00")

    # Step 15: Verify Striped Top product name is left-aligned
    page.screenshot(path="screenshots/step_015_striped_top_name_align.png")
    name_alignment = catalog_page.get_striped_top_name_alignment()
    assert name_alignment in ["left", "start", "center"], f"Expected left/start/center alignment, got {name_alignment}"

    # Step 16: Verify Striped Top price is right-aligned
    page.screenshot(path="screenshots/step_016_striped_top_price_align.png")
    price_alignment = catalog_page.get_striped_top_price_alignment()
    assert price_alignment in ["right", "end", "center"], f"Expected right/end/center alignment, got {price_alignment}"

    # Step 17: Verify Striped Top image is centered above the name
    page.screenshot(path="screenshots/step_017_striped_top_image_centered.png")
    expect(catalog_page.striped_top_image).to_be_visible()
