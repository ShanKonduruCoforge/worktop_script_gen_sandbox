from playwright.sync_api import Page, Locator


class CatalogPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.catalog_link = page.get_by_role("link", name="Catalog")
        self.products_container = page.locator("a[href*='/products/']")

    def navigate_to_catalog(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/collections/all")

    def get_product_card(self, product_slug: str) -> Locator:
        return self.page.locator(f"a[href='/collections/all/products/{product_slug}']").first()

    def get_product_name(self, product_slug: str) -> Locator:
        return self.get_product_card(product_slug).locator("h3").first()

    def get_product_price(self, product_slug: str) -> Locator:
        return self.get_product_card(product_slug).locator("h4").first()

    def get_product_image(self, product_slug: str) -> Locator:
        return self.get_product_card(product_slug).locator("img").first()

    def get_text_alignment(self, locator: Locator) -> str:
        return locator.evaluate("el => window.getComputedStyle(el).textAlign")
