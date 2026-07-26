"""Shared fixtures for Playwright UI tests."""
import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "http://localhost:3000"

def navigate_to(page, nav_label: str):
    """Click a sidebar navigation item by its visible text label."""
    # Use robust css locator to match link text
    page.locator(f'nav a:has-text("{nav_label}")').first.click()
    page.wait_for_timeout(500)

@pytest.fixture(scope="session")
def browser_page():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.wait_for_load_state("networkidle")
        yield page
        browser.close()
