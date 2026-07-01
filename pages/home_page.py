from playwright.sync_api import Page


class HomePage:
    """Page Object Model for the Sauce Demo homepage."""

    def __init__(self, page: Page) -> None:
        """
        Initialize HomePage with Playwright page instance.

        Args:
            page: Playwright Page object
        """
        self.page = page
        # Locators - named by UI purpose, not DOM attributes
        self.catalog_link = self.page.locator('a[href="/collections/all"]')
        self.header_menu = self.page.locator('nav').first
        self.page_title = self.page.locator('h1')

    def navigate(self, url: str) -> None:
        """
        Navigate to the homepage.

        Args:
            url: Base URL to navigate to (from env: BASE_URL)
        """
        self.page.goto(url)

    def click_catalog_link(self) -> None:
        """Click the Catalog navigation link in the header menu."""
        self.catalog_link.click()
