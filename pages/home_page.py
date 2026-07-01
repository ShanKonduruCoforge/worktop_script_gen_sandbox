from playwright.sync_api import Page


class HomePage:
    """Page Object Model for the Sauce Demo homepage."""

    def __init__(self, page: Page) -> None:
        self.page = page
        # Locators named by UI purpose, not DOM attributes
        self.catalog_link = page.get_by_role("link", name="Catalog")
        self.header_menu = page.locator("nav").first
        self.home_link = page.get_by_role("link", name="Home")

    def navigate(self, base_url: str) -> None:
        """Navigate to the homepage."""
        self.page.goto(base_url)

    def click_catalog_link(self) -> None:
        """Click the Catalog navigation link."""
        self.catalog_link.click()
