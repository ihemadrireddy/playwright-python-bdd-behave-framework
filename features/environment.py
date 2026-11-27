import os
from playwright.sync_api import sync_playwright
from features.utils.config import Config
from features.pages.login_page import LoginPage
from features.pages.inventory_page import InventoryPage
from features.pages.cart_page import CartPage
from features.pages.checkout_page import CheckoutPage

def before_all(context):
    """Initializes Playwright instance and launches the browser."""
    context.playwright = sync_playwright().start()
    browser_type = getattr(context.playwright, Config.BROWSER)
    context.browser = browser_type.launch(
        headless=Config.HEADLESS,
        slow_mo=Config.SLOW_MO
    )

def before_scenario(context, scenario):
    """Initializes a fresh isolated browser context and page per scenario."""
    context.browser_context = context.browser.new_context(
        viewport={"width": 1280, "height": 720},
        ignore_https_errors=True
    )
    context.browser_context.tracing.start(screenshots=True, snapshots=True, sources=True)
    context.page = context.browser_context.new_page()

    # Instantiate Page Objects
    context.login_page = LoginPage(context.page)
    context.inventory_page = InventoryPage(context.page)
    context.cart_page = CartPage(context.page)
    context.checkout_page = CheckoutPage(context.page)

def after_scenario(context, scenario):
    """Captures screenshot and trace on scenario failure, then cleans up."""
    if scenario.status == "failed":
        os.makedirs("reports/screenshots", exist_ok=True)
        os.makedirs("reports/traces", exist_ok=True)
        sanitized_name = scenario.name.replace(" ", "_").replace("/", "_")
        screenshot_path = f"reports/screenshots/{sanitized_name}.png"
        trace_path = f"reports/traces/{sanitized_name}.zip"

        context.page.screenshot(path=screenshot_path, full_page=True)
        context.browser_context.tracing.stop(path=trace_path)
    else:
        context.browser_context.tracing.stop()

    context.page.close()
    context.browser_context.close()

def after_all(context):
    """Closes browser and stops Playwright session."""
    context.browser.close()
    context.playwright.stop()
