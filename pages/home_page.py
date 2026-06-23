from playwright.sync_api import Page


class HomePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.catalog_link = page.locator('a[href="/collections/all"]')

    def navigate(self, base_url: str) -> None:
        """Navigate to the homepage."""
        self.page.goto(base_url)
        self.page.wait_for_load_state("networkidle")

    def click_catalog_link(self) -> None:
        """Click on the Catalog navigation link."""
        self.catalog_link.click()
