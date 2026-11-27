from typing import List
from playwright.sync_api import Page, Locator
from features.pages.base_page import BasePage

class InventoryPage(BasePage):
    """Page Object for Dashboard / Products Catalog."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.title_header: Locator = page.locator('[data-test="title"]')
        self.inventory_items: Locator = page.locator(".inventory_item")
        self.item_names: Locator = page.locator(".inventory_item_name")
        self.item_prices: Locator = page.locator(".inventory_item_price")
        self.sort_dropdown: Locator = page.locator('[data-test="product-sort-container"]')
        self.cart_badge: Locator = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link: Locator = page.locator('[data-test="shopping-cart-link"]')
        self.menu_button: Locator = page.locator("#react-burger-menu-btn")
        self.logout_link: Locator = page.locator('[data-test="logout-sidebar-link"]')

    def get_header_title(self) -> str:
        return self.title_header.inner_text().strip()

    def get_items_count(self) -> int:
        return self.inventory_items.count()

    def get_all_product_names(self) -> List[str]:
        return self.item_names.all_inner_texts()

    def get_all_product_prices(self) -> List[float]:
        return [float(p.replace("$", "").strip()) for p in self.item_prices.all_inner_texts()]

    def add_product_to_cart(self, product_name: str) -> None:
        button_id = f"add-to-cart-{product_name.lower().replace(' ', '-')}"
        self.page.locator(f'[data-test="{button_id}"]').click()

    def get_cart_badge_count(self) -> int:
        if self.cart_badge.is_visible():
            return int(self.cart_badge.inner_text())
        return 0

    def select_sort_option(self, option_value: str) -> None:
        self.sort_dropdown.select_option(value=option_value)

    def go_to_cart(self) -> None:
        self.cart_link.click()

    def logout(self) -> None:
        self.menu_button.click()
        self.logout_link.click()
