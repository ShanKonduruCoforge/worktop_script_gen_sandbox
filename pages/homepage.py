from playwright.sync_api import Page


class HomePage:
    """Page object for the Sauce Demo homepage."""

    def __init__(self, page: Page) -> None:
        """
        Initialize HomePage with Playwright page instance.

        Args:
            page: Playwright Page object.
        """
        self.page = page
        self.header_logo = page.locator("h1 a img[alt='Sauce Demo']")
        self.catalog_nav_link = page.get_by_role("link", name="Catalog")

    def navigate(self, base_url: str) -> None:
        """
        Navigate to the homepage (from env: BASE_URL).

        Args:
            base_url: Application base URL.
        """
        self.page.goto(base_url)

    def click_catalog_link(self) -> None:
        """Click on the 'Catalog' navigation link in the sidebar."""
        self.catalog_nav_link.click()
