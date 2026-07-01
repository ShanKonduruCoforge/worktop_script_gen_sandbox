from playwright.sync_api import Page


class CatalogPage:
    """Page Object Model for the Sauce Demo catalog/products page."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.products_heading = page.locator('h1')
        self.product_items = page.locator('h3')
        self.breadcrumb_products = page.locator('a[href="/collections/all"]')
