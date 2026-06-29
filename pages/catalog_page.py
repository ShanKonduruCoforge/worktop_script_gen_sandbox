from playwright.sync_api import Page


class CatalogPage:
    """Page Object Model for the Sauce Demo catalog/products page."""

    def __init__(self, page: Page) -> None:
        """Initialize CatalogPage with a Playwright page instance.

        Args:
            page: Playwright Page object
        """
        self.page = page
        self.products_heading = page.get_by_role("heading", name="Products", exact=True)
        self.breadcrumb_products = page.get_by_role("link", name="Products")
        self.product_listings = page.locator("img[alt*='jacket'], img[alt*='sandals'], img[alt*='heels']")

    def is_products_heading_visible(self) -> bool:
        """Check if the Products heading is visible.

        Returns:
            bool: True if Products heading is visible, False otherwise
        """
        return self.products_heading.is_visible()

    def wait_for_page_load(self) -> None:
        """Wait for the catalog page to fully load."""
        self.page.wait_for_load_state("networkidle")
