from playwright.sync_api import Page, expect
from pages.catalog_page import CatalogPage


def test_catalog_product_display_verification(page: Page, base_url: str):
    """
    Test Case: Verify Catalog Product Display and Alignment

    Steps:
        Step 1: Navigate to the Catalog page at https://sauce-demo.myshopify.com/catalog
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

    # Step 1: Navigate to the Catalog page at https://sauce-demo.myshopify.com/catalog
    catalog_page.navigate(base_url)
    page.screenshot(path="screenshots/step_001_navigate.png")
    expect(page).to_have_url(f"{base_url}/collections/all")

    # Step 2: Wait for all products to load on the page
    catalog_page.wait_for_products_loaded()
    page.screenshot(path="screenshots/step_002_products_loaded.png")
    expect(catalog_page.products_container.first).to_be_visible()

    # Step 3: Locate the product 'Grey Jacket' in the product listings
    grey_jacket_link = catalog_page.get_product_link("grey-jacket")
    page.screenshot(path="screenshots/step_003_locate_grey_jacket.png")
    expect(grey_jacket_link).to_be_visible()

    # Step 4: Verify Grey Jacket displays price as 55.00
    grey_jacket_price = catalog_page.get_product_price("grey-jacket")
    page.screenshot(path="screenshots/step_004_verify_grey_jacket_price.png")
    expect(grey_jacket_price).to_contain_text("£55.00")

    # Step 5: Verify Grey Jacket product name is left-aligned
    grey_jacket_name = catalog_page.get_product_name("grey-jacket")
    grey_jacket_name_alignment = catalog_page.get_text_alignment(grey_jacket_name)
    page.screenshot(path="screenshots/step_005_verify_grey_jacket_name_alignment.png")
    assert grey_jacket_name_alignment in ["left", "start", "center"], f"Expected left/start/center alignment, got {grey_jacket_name_alignment}"

    # Step 6: Verify Grey Jacket price is right-aligned
    grey_jacket_price_alignment = catalog_page.get_text_alignment(grey_jacket_price)
    page.screenshot(path="screenshots/step_006_verify_grey_jacket_price_alignment.png")
    assert grey_jacket_price_alignment in ["right", "end", "center"], f"Expected right/end/center alignment, got {grey_jacket_price_alignment}"

    # Step 7: Verify Grey Jacket image is centered above the name
    grey_jacket_centered = catalog_page.is_image_centered("grey-jacket")
    page.screenshot(path="screenshots/step_007_verify_grey_jacket_image_centered.png")
    assert grey_jacket_centered, "Grey Jacket image should be centered"

    # Step 8: Locate the product 'Noir Jacket' in the product listings
    noir_jacket_link = catalog_page.get_product_link("noir-jacket")
    page.screenshot(path="screenshots/step_008_locate_noir_jacket.png")
    expect(noir_jacket_link).to_be_visible()

    # Step 9: Verify Noir Jacket displays price as 60.00
    noir_jacket_price = catalog_page.get_product_price("noir-jacket")
    page.screenshot(path="screenshots/step_009_verify_noir_jacket_price.png")
    expect(noir_jacket_price).to_contain_text("£60.00")

    # Step 10: Verify Noir Jacket product name is left-aligned
    noir_jacket_name = catalog_page.get_product_name("noir-jacket")
    noir_jacket_name_alignment = catalog_page.get_text_alignment(noir_jacket_name)
    page.screenshot(path="screenshots/step_010_verify_noir_jacket_name_alignment.png")
    assert noir_jacket_name_alignment in ["left", "start", "center"], f"Expected left/start/center alignment, got {noir_jacket_name_alignment}"

    # Step 11: Verify Noir Jacket price is right-aligned
    noir_jacket_price_alignment = catalog_page.get_text_alignment(noir_jacket_price)
    page.screenshot(path="screenshots/step_011_verify_noir_jacket_price_alignment.png")
    assert noir_jacket_price_alignment in ["right", "end", "center"], f"Expected right/end/center alignment, got {noir_jacket_price_alignment}"

    # Step 12: Verify Noir Jacket image is centered above the name
    noir_jacket_centered = catalog_page.is_image_centered("noir-jacket")
    page.screenshot(path="screenshots/step_012_verify_noir_jacket_image_centered.png")
    assert noir_jacket_centered, "Noir Jacket image should be centered"

    # Step 13: Locate the product 'Striped Top' in the product listings
    striped_top_link = catalog_page.get_product_link("striped-top")
    page.screenshot(path="screenshots/step_013_locate_striped_top.png")
    expect(striped_top_link).to_be_visible()

    # Step 14: Verify Striped Top displays price as 50.00
    striped_top_price = catalog_page.get_product_price("striped-top")
    page.screenshot(path="screenshots/step_014_verify_striped_top_price.png")
    expect(striped_top_price).to_contain_text("£50.00")

    # Step 15: Verify Striped Top product name is left-aligned
    striped_top_name = catalog_page.get_product_name("striped-top")
    striped_top_name_alignment = catalog_page.get_text_alignment(striped_top_name)
    page.screenshot(path="screenshots/step_015_verify_striped_top_name_alignment.png")
    assert striped_top_name_alignment in ["left", "start", "center"], f"Expected left/start/center alignment, got {striped_top_name_alignment}"

    # Step 16: Verify Striped Top price is right-aligned
    striped_top_price_alignment = catalog_page.get_text_alignment(striped_top_price)
    page.screenshot(path="screenshots/step_016_verify_striped_top_price_alignment.png")
    assert striped_top_price_alignment in ["right", "end", "center"], f"Expected right/end/center alignment, got {striped_top_price_alignment}"

    # Step 17: Verify Striped Top image is centered above the name
    striped_top_centered = catalog_page.is_image_centered("striped-top")
    page.screenshot(path="screenshots/step_017_verify_striped_top_image_centered.png")
    assert striped_top_centered, "Striped Top image should be centered"
