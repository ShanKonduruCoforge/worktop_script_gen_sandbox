from playwright.sync_api import Page


class CatalogPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.products_container = page.locator('a[href*="/products/"]')

    def navigate(self, base_url: str) -> None:
        """Navigate to the catalog page."""
        self.page.goto(f"{base_url}/collections/all")

    def wait_for_products_to_load(self) -> None:
        """Wait for product items to be visible."""
        self.products_container.first.wait_for(state="visible")

    def get_product_count(self) -> int:
        """Return the total number of products visible."""
        return self.products_container.count()

    def get_product_locator(self, product_name: str):
        """Get the product container locator by product name."""
        # Convert product name to URL slug format (e.g., "Grey Jacket" -> "grey-jacket")
        product_slug = product_name.lower().replace(" ", "-")
        return self.page.locator(f'a[href*="{product_slug}"]')

    def get_product_name_locator(self, product_name: str):
        """Get the product name heading (h3) locator."""
        product_locator = self.get_product_locator(product_name)
        return product_locator.locator("h3")

    def get_product_price_locator(self, product_name: str):
        """Get the product price heading (h4) locator."""
        product_locator = self.get_product_locator(product_name)
        return product_locator.locator("h4")

    def get_product_image_locator(self, product_name: str):
        """Get the product image locator."""
        product_locator = self.get_product_locator(product_name)
        return product_locator.locator("img")

    def get_product_price_text(self, product_name: str) -> str:
        """Get the price text for a product."""
        price_locator = self.get_product_price_locator(product_name)
        return price_locator.text_content().strip()

    def get_product_name_text(self, product_name: str) -> str:
        """Get the name text for a product."""
        name_locator = self.get_product_name_locator(product_name)
        return name_locator.text_content().strip()

    def get_css_property(self, locator, property_name: str) -> str:
        """Get a CSS property value from a locator."""
        return locator.evaluate(f"el => window.getComputedStyle(el).{property_name}")
