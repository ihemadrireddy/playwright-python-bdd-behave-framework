from playwright.sync_api import Page, Locator
from features.pages.base_page import BasePage

class LoginPage(BasePage):
    """Page Object for SauceDemo Login Page."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input: Locator = page.locator('[data-test="username"]')
        self.password_input: Locator = page.locator('[data-test="password"]')
        self.login_button: Locator = page.locator('[data-test="login-button"]')
        self.error_message: Locator = page.locator('[data-test="error"]')

    def load(self) -> None:
        self.navigate_to("/")

    def enter_username(self, username: str) -> None:
        self.username_input.fill(username)

    def enter_password(self, password: str) -> None:
        self.password_input.fill(password)

    def click_login(self) -> None:
        self.login_button.click()

    def login(self, username: str, password: str) -> None:
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self) -> str:
        return self.error_message.inner_text().strip()

    def is_error_displayed(self) -> bool:
        return self.error_message.is_visible()
