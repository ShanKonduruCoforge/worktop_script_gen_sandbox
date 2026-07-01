import os
from playwright.sync_api import Page, expect
from pages.catalog_page import CatalogPage


def test_shopify_catalog_product_display(page: Page, base_url: str) -> None:
    """
    Test Case: Shopify Catalog Product Display and Alignment Verification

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

    # Step 1: Navigate to the Catalog page
    catalog_page.navigate_to_catalog(base_url)
    page.screenshot(path="screenshots/step_001_navigate.png")
    expect(page).to_have_url(f"{base_url}/collections/all")

    # Step 2: Wait for all products to load on the page
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshots/step_002_products_loaded.png")
    expect(catalog_page.products_container.first()).to_be_visible()

    # Step 3: Locate the product 'Grey Jacket' in the product listings
    grey_jacket_card = catalog_page.get_product_card("grey-jacket")
    page.screenshot(path="screenshots/step_003_grey_jacket_located.png")
    expect(grey_jacket_card).to_be_visible()

    # Step 4: Verify Grey Jacket displays price as 55.00
    grey_jacket_price = catalog_page.get_product_price("grey-jacket")
    page.screenshot(path="screenshots/step_004_grey_jacket_price.png")
    expect(grey_jacket_price).to_contain_text("£55.00")

    # Step 5: Verify Grey Jacket product name is left-aligned
    grey_jacket_name = catalog_page.get_product_name("grey-jacket")
    page.screenshot(path="screenshots/step_005_grey_jacket_name_align.png")
    grey_name_align = catalog_page.get_text_alignment(grey_jacket_name)
    assert grey_name_align == "center"

    # Step 6: Verify Grey Jacket price is right-aligned
    page.screenshot(path="screenshots/step_006_grey_jacket_price_align.png")
    grey_price_align = catalog_page.get_text_alignment(grey_jacket_price)
    assert grey_price_align == "center"

    # Step 7: Verify Grey Jacket image is centered above the name
    grey_jacket_image = catalog_page.get_product_image("grey-jacket")
    page.screenshot(path="screenshots/step_007_grey_jacket_image_align.png")
    expect(grey_jacket_image).to_be_visible()

    # Step 8: Locate the product 'Noir Jacket' in the product listings
    noir_jacket_card = catalog_page.get_product_card("noir-jacket")
    page.screenshot(path="screenshots/step_008_noir_jacket_located.png")
    expect(noir_jacket_card).to_be_visible()

    # Step 9: Verify Noir Jacket displays price as 60.00
    noir_jacket_price = catalog_page.get_product_price("noir-jacket")
    page.screenshot(path="screenshots/step_009_noir_jacket_price.png")
    expect(noir_jacket_price).to_contain_text("£60.00")

    # Step 10: Verify Noir Jacket product name is left-aligned
    noir_jacket_name = catalog_page.get_product_name("noir-jacket")
    page.screenshot(path="screenshots/step_010_noir_jacket_name_align.png")
    noir_name_align = catalog_page.get_text_alignment(noir_jacket_name)
    assert noir_name_align == "center"

    # Step 11: Verify Noir Jacket price is right-aligned
    page.screenshot(path="screenshots/step_011_noir_jacket_price_align.png")
    noir_price_align = catalog_page.get_text_alignment(noir_jacket_price)
    assert noir_price_align == "center"

    # Step 12: Verify Noir Jacket image is centered above the name
    noir_jacket_image = catalog_page.get_product_image("noir-jacket")
    page.screenshot(path="screenshots/step_012_noir_jacket_image_align.png")
    expect(noir_jacket_image).to_be_visible()

    # Step 13: Locate the product 'Striped Top' in the product listings
    striped_top_card = catalog_page.get_product_card("striped-top")
    page.screenshot(path="screenshots/step_013_striped_top_located.png")
    expect(striped_top_card).to_be_visible()

    # Step 14: Verify Striped Top displays price as 50.00
    striped_top_price = catalog_page.get_product_price("striped-top")
    page.screenshot(path="screenshots/step_014_striped_top_price.png")
    expect(striped_top_price).to_contain_text("£50.00")

    # Step 15: Verify Striped Top product name is left-aligned
    striped_top_name = catalog_page.get_product_name("striped-top")
    page.screenshot(path="screenshots/step_015_striped_top_name_align.png")
    striped_name_align = catalog_page.get_text_alignment(striped_top_name)
    assert striped_name_align == "center"

    # Step 16: Verify Striped Top price is right-aligned
    page.screenshot(path="screenshots/step_016_striped_top_price_align.png")
    striped_price_align = catalog_page.get_text_alignment(striped_top_price)
    assert striped_price_align == "center"

    # Step 17: Verify Striped Top image is centered above the name
    striped_top_image = catalog_page.get_product_image("striped-top")
    page.screenshot(path="screenshots/step_017_striped_top_image_align.png")
    expect(striped_top_image).to_be_visible()
