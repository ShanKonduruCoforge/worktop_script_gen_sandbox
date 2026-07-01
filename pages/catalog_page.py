from playwright.sync_api import Page


class CatalogPage:
    """Page object for the Sauce Demo catalog/products page."""

    def __init__(self, page: Page) -> None:
        """
        Initialize CatalogPage with Playwright page instance.

        Args:
            page: Playwright Page object.
        """
        self.page = page
        self.page_heading = page.get_by_role("heading", name="Products", exact=True)
        self.product_listings = page.locator("h3")
        self.breadcrumb_products_link = page.get_by_role("link", name="Products")
