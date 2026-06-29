from playwright.sync_api import Page


class HomePage:
    """Page Object Model for the Sauce Demo homepage."""

    def __init__(self, page: Page) -> None:
        """Initialize HomePage with a Playwright page instance.

        Args:
            page: Playwright Page object
        """
        self.page = page
        self.catalog_link = page.get_by_role("link", name="Catalog")
        self.home_link = page.get_by_role("link", name="Home")
        self.header_banner = page.locator("banner")

    def navigate(self, url: str) -> None:
        """Navigate to the homepage.

        Args:
            url: The homepage URL
        """
        self.page.goto(url)

    def click_catalog(self) -> None:
        """Click on the Catalog navigation link."""
        self.catalog_link.click()

    def is_catalog_link_visible(self) -> bool:
        """Check if the Catalog link is visible.

        Returns:
            bool: True if Catalog link is visible, False otherwise
        """
        return self.catalog_link.is_visible()
