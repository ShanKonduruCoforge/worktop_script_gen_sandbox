from playwright.sync_api import Page


class CatalogPage:
    """Page Object Model for the Sauce Demo catalog/products page."""

    def __init__(self, page: Page) -> None:
        self.page = page
        # Locators named by UI purpose, not DOM attributes
        self.products_heading = page.get_by_role("heading", name="Products", exact=True)
        self.product_items = page.locator("a[href*='/collections/all/products/']")
        self.breadcrumb_products_link = page.get_by_role("link", name="Products")

    def get_product_count(self) -> int:
        """Return the number of product items displayed on the page."""
        return self.product_items.count()
