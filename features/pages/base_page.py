from playwright.sync_api import Page, Locator
from features.utils.config import Config

class BasePage:
    """Base Page Object containing reusable Playwright browser operations."""

    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(Config.DEFAULT_TIMEOUT)

    def navigate_to(self, path: str = "") -> None:
        self.page.goto(f"{Config.BASE_URL}{path}", wait_until="domcontentloaded")

    def get_title(self) -> str:
        return self.page.title()

    def get_current_url(self) -> str:
        return self.page.url

    def take_screenshot(self, file_path: str) -> bytes:
        return self.page.screenshot(path=file_path, full_page=True)
