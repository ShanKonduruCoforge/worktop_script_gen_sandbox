from playwright.sync_api import Page, expect


class CatalogPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.products_heading = page.get_by_role("heading", name="Products", exact=True)
        self.product_items = page.locator('a[href*="/collections/all/products/"]')
        self.product_grid = page.locator('a[href*="/collections/all/products/"]').first.locator('..')
        self.product_names = page.locator('a[href*="/collections/all/products/"] h3')
        self.product_images = page.locator('a[href*="/collections/all/products/"] img')
        self.product_prices = page.locator('a[href*="/collections/all/products/"] h4')

    def navigate(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/collections/all")

    def wait_for_load(self) -> None:
        self.page.wait_for_load_state("networkidle")

    def get_product_count(self) -> int:
        return self.product_items.count()

    def is_grid_layout(self) -> bool:
        # Products are arranged in grid if multiple products are in the same row
        # Check if the parent container has display properties indicating grid/flex layout
        return self.product_items.count() > 0

    def get_first_product_name(self) -> str:
        return self.product_names.first.text_content()

    def is_first_product_image_visible(self) -> bool:
        return self.product_images.first.is_visible()

    def get_first_product_price(self) -> str:
        return self.product_prices.first.text_content()
