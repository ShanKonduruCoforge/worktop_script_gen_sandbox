from playwright.sync_api import Page


class HomePage:
    """Page Object Model for the Sauce Demo homepage."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.header_menu = page.locator('nav a[href="/collections/all"]')
        self.catalog_link = page.locator('a[href="/collections/all"]')
        self.site_heading = page.locator('h1')

    def navigate(self, base_url: str) -> None:
        """
        Navigate to the homepage.

        Args:
            base_url: Application base URL (from env: BASE_URL)
        """
        self.page.goto(base_url)

    def click_catalog_link(self) -> None:
        """Click the Catalog navigation link in the header menu."""
        self.catalog_link.first.click()
