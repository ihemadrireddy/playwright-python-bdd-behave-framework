from typing import List
from playwright.sync_api import Page, Locator
from features.pages.base_page import BasePage

class CartPage(BasePage):
    """Page Object for Cart."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.item_names: Locator = page.locator(".inventory_item_name")
        self.checkout_button: Locator = page.locator('[data-test="checkout"]')

    def get_cart_item_names(self) -> List[str]:
        return self.item_names.all_inner_texts()

    def proceed_to_checkout(self) -> None:
        self.checkout_button.click()
