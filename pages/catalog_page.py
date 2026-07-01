import os
from playwright.sync_api import Page


class CatalogPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_links = page.locator("a[href*='/products/']")
        self.grey_jacket_link = page.locator("a[href='/collections/all/products/grey-jacket']")
        self.grey_jacket_name = self.grey_jacket_link.locator("h3")
        self.grey_jacket_price = self.grey_jacket_link.locator("h4")
        self.grey_jacket_image = self.grey_jacket_link.locator("img")
        self.noir_jacket_link = page.locator("a[href='/collections/all/products/noir-jacket']")
        self.noir_jacket_name = self.noir_jacket_link.locator("h3")
        self.noir_jacket_price = self.noir_jacket_link.locator("h4")
        self.noir_jacket_image = self.noir_jacket_link.locator("img")
        self.striped_top_link = page.locator("a[href='/collections/all/products/striped-top']")
        self.striped_top_name = self.striped_top_link.locator("h3")
        self.striped_top_price = self.striped_top_link.locator("h4")
        self.striped_top_image = self.striped_top_link.locator("img")

    def navigate(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/collections/all")

    def get_product_count(self) -> int:
        return self.product_links.count()

    def is_grey_jacket_visible(self) -> bool:
        return self.grey_jacket_link.is_visible()

    def get_grey_jacket_price_text(self) -> str:
        return self.grey_jacket_price.text_content().strip()

    def get_grey_jacket_name_alignment(self) -> str:
        return self.grey_jacket_name.evaluate("el => window.getComputedStyle(el).textAlign")

    def get_grey_jacket_price_alignment(self) -> str:
        return self.grey_jacket_price.evaluate("el => window.getComputedStyle(el).textAlign")

    def is_grey_jacket_image_centered(self) -> bool:
        img_box = self.grey_jacket_image.bounding_box()
        parent_box = self.grey_jacket_link.bounding_box()
        if img_box and parent_box:
            img_center = img_box['x'] + img_box['width'] / 2
            parent_center = parent_box['x'] + parent_box['width'] / 2
            return abs(img_center - parent_center) < 5
        return False

    def is_noir_jacket_visible(self) -> bool:
        return self.noir_jacket_link.is_visible()

    def get_noir_jacket_price_text(self) -> str:
        return self.noir_jacket_price.text_content().strip()

    def get_noir_jacket_name_alignment(self) -> str:
        return self.noir_jacket_name.evaluate("el => window.getComputedStyle(el).textAlign")

    def get_noir_jacket_price_alignment(self) -> str:
        return self.noir_jacket_price.evaluate("el => window.getComputedStyle(el).textAlign")

    def is_noir_jacket_image_centered(self) -> bool:
        img_box = self.noir_jacket_image.bounding_box()
        parent_box = self.noir_jacket_link.bounding_box()
        if img_box and parent_box:
            img_center = img_box['x'] + img_box['width'] / 2
            parent_center = parent_box['x'] + parent_box['width'] / 2
            return abs(img_center - parent_center) < 5
        return False

    def is_striped_top_visible(self) -> bool:
        return self.striped_top_link.is_visible()

    def get_striped_top_price_text(self) -> str:
        return self.striped_top_price.text_content().strip()

    def get_striped_top_name_alignment(self) -> str:
        return self.striped_top_name.evaluate("el => window.getComputedStyle(el).textAlign")

    def get_striped_top_price_alignment(self) -> str:
        return self.striped_top_price.evaluate("el => window.getComputedStyle(el).textAlign")

    def is_striped_top_image_centered(self) -> bool:
        img_box = self.striped_top_image.bounding_box()
        parent_box = self.striped_top_link.bounding_box()
        if img_box and parent_box:
            img_center = img_box['x'] + img_box['width'] / 2
            parent_center = parent_box['x'] + parent_box['width'] / 2
            return abs(img_center - parent_center) < 5
        return False
