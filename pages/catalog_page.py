from playwright.sync_api import Page


class CatalogPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.products_container = page.locator("a[href^='/collections/all/products/']")

    def navigate(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/collections/all")

    def get_product_link(self, product_slug: str):
        return self.page.locator(f"a[href='/collections/all/products/{product_slug}']")

    def get_product_name(self, product_slug: str):
        return self.get_product_link(product_slug).locator("h3")

    def get_product_price(self, product_slug: str):
        return self.get_product_link(product_slug).locator("h4")

    def get_product_image(self, product_slug: str):
        return self.get_product_link(product_slug).locator("img")

    def wait_for_products_loaded(self) -> None:
        self.products_container.first.wait_for(state="visible", timeout=10000)

    def get_text_alignment(self, locator) -> str:
        return locator.evaluate("el => window.getComputedStyle(el).textAlign")

    def is_image_centered(self, product_slug: str) -> bool:
        link = self.get_product_link(product_slug)
        link_alignment = link.evaluate("el => window.getComputedStyle(el).textAlign")
        return link_alignment == "center"
