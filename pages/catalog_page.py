from playwright.sync_api import Page, expect


class CatalogPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.page_heading = page.locator('h1:has-text("Products")')
        self.breadcrumb_products = page.locator('a[href="/collections/all"]:has-text("Products")')

    def wait_for_page_load(self) -> None:
        """Wait for the Catalog page to load completely."""
        self.page.wait_for_url("**/collections/all")
        self.page.wait_for_load_state("networkidle")

    def verify_page_loaded(self) -> None:
        """Verify that the Catalog page has loaded successfully."""
        expect(self.page_heading).to_be_visible()
        expect(self.breadcrumb_products).to_be_visible()
