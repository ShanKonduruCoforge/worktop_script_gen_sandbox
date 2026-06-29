from playwright.sync_api import Page


class CatalogPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.products_heading = page.locator('h1:has-text("Products")')
        self.product_grid = page.locator('div[class*="collection"]')

    def wait_for_page_load(self) -> None:
        """Wait for the catalog page to load completely."""
        self.page.wait_for_load_state("networkidle")

    def get_products_heading(self):
        """Return the Products heading locator."""
        return self.products_heading
