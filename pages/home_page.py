from playwright.sync_api import Page


class HomePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.catalog_link = page.locator('a[href="/collections/all"]')

    def navigate(self, base_url: str) -> None:
        """Navigate to the homepage."""
        self.page.goto(base_url)

    def get_catalog_link(self):
        """Return the Catalog navigation link locator."""
        return self.catalog_link

    def click_catalog(self) -> None:
        """Click the Catalog navigation link."""
        self.catalog_link.click()
