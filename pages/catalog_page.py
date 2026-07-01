from playwright.sync_api import Page


class CatalogPage:
    """Page Object Model for the Sauce Demo Catalog/Products page."""

    def __init__(self, page: Page) -> None:
        """
        Initialize CatalogPage with Playwright page instance.

        Args:
            page: Playwright Page object
        """
        self.page = page
        # Locators - named by UI purpose, not DOM attributes
        self.page_heading = self.page.locator('h1')
        self.product_listings = self.page.locator('h3')
        self.breadcrumb_products = self.page.locator('a[href="/collections/all"]').last

    def wait_for_products_visible(self) -> None:
        """Wait for product listings to be visible on the catalog page."""
        self.product_listings.first.wait_for(state="visible")
